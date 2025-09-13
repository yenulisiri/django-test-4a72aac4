from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer, CalculationInputSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculation = Calculation.objects.create(result=5.0)

    def test_calculation_serializer_valid_data(self):
        data = {'result': 10.0}
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.result, 10.0)

    def test_calculation_serializer_invalid_data(self):
        pass

    def test_calculation_input_serializer_valid_data(self):
        data = {'num1': 2.0, 'num2': 3.0, 'operation': 'add'}
        serializer = CalculationInputSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        self.assertEqual(serializer.validated_data['num1'], 2.0)
        self.assertEqual(serializer.validated_data['num2'], 3.0)
        self.assertEqual(serializer.validated_data['operation'], 'add')

    def test_calculation_input_serializer_invalid_data(self):
        data = {'num1': 'abc', 'num2': 3.0, 'operation': 'add'}
        serializer = CalculationInputSerializer(data=data)
        self.assertFalse(serializer.is_valid())

        data = {'num1': 2.0, 'num2': 3.0, 'operation': 'invalid'}
        serializer = CalculationInputSerializer(data=data)
        self.assertFalse(serializer.is_valid())