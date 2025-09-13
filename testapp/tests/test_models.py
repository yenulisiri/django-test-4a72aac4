from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        calculation = Calculation.objects.create(result=10.5)
        self.assertEqual(calculation.result, 10.5)
        self.assertEqual(str(calculation), "Current Result: 10.5")

    def test_model_validation(self):
        pass
        
    def test_model_methods(self):
        pass