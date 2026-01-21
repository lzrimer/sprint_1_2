from django.test import TestCase

# Create your tests here.
import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from .models import PerevalAdded

@pytest.mark.django_db
def test_submit_and_get_pereval():
    client = APIClient()

    data = {
        "raw_data": {
            "user": {
                "email": "test@test.ru",
                "phone": "79999999999",
                "fam": "Иванов",
                "name": "Иван",
                "otc": "Иванович"
            }
        },
        "images": {}
    }

    response = client.post("/submitData/", data, format="json")
    assert response.status_code == 201

    pereval_id = response.data["id"]

    response = client.get(f"/submitData/{pereval_id}/")
    assert response.status_code == 200
    assert response.data["status"] == "new"
