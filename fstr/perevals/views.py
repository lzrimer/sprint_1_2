from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.generics import RetrieveAPIView
from rest_framework.generics import ListAPIView
from .models import PerevalAdded
from .serializers import PerevalSerializer

class SubmitDataView(APIView):

    def post(self, request):
        serializer = PerevalSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(
                {"status": "success", "id": serializer.instance.id},
                status=status.HTTP_201_CREATED
            )

        return Response(
            {"status": "error", "errors": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )

class PerevalDetailView(RetrieveAPIView):
    queryset = PerevalAdded.objects.all()
    serializer_class = PerevalSerializer

class PerevalUpdateView(APIView):

    def patch(self, request, pk):
        try:
            pereval = PerevalAdded.objects.get(pk=pk)
        except PerevalAdded.DoesNotExist:
            return Response(
                {"state": 0, "message": "Запись не найдена"},
                status=status.HTTP_404_NOT_FOUND
            )

        if pereval.status != 'new':
            return Response(
                {"state": 0, "message": "Редактирование запрещено, статус не new"},
                status=status.HTTP_400_BAD_REQUEST
            )

        data = request.data.copy()

        # запрещённые поля
        user = data.get("raw_data", {}).get("user", {})
        old_user = pereval.raw_data.get("user", {})

        for field in ["fam", "name", "otc", "email", "phone"]:
            if field in user:
                user[field] = old_user.get(field)

        serializer = PerevalSerializer(pereval, data=data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return Response({"state": 1, "message": "Запись обновлена"})

        return Response(
            {"state": 0, "message": serializer.errors},
            status=status.HTTP_400_BAD_REQUEST
        )

class PerevalUserListView(ListAPIView):
    serializer_class = PerevalSerializer

    def get_queryset(self):
        email = self.request.query_params.get('user__email')
        return PerevalAdded.objects.filter(raw_data__user__email=email)
