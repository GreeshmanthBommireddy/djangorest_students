from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from . import models
from django.urls import reverse
from . import serializers
# Create your tests here.


class students(APITestCase):
    def test_post(self):
        _data = {
            "student_name" : "Yash",
            "students_rollno" : "2303139",
            "student_spi" : "8.5",
        }

        _response = self.client.post('/api/students/', data = _data, format="json")
        _data = _response.json()
        self.assertEqual(_response.status_code,status.HTTP_200_OK)


    def test_model(self):
        items = models.students.__dict__.keys()
        item_key = [key for key in models.students.__dict__.keys() if not key.startswith('__')]
        item_key.remove('MultipleObjectsReturned')
        item_key.remove('objects')
        item_key.remove('_meta')
        item_key.remove('DoesNotExist')
        item = set(item_key)  #converting to set may convert multiple entries to single but this doesnt affect the table in postgresql
        _data = {
            "id",
            "student_name",
            "students_rollno",
            "student_spi",
        }
        self.assertEqual(_data , item)

  