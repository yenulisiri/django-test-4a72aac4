from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator')

    def test_get_endpoint(self):
        Calculation.objects.create(result=5.0)  # Ensure a calculation object exists
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)

        Calculation.objects.all().delete()  # No object should be created
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_post_endpoint_addition_positive(self):
        data = {'num1': 1.5, 'num2': 2.5, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 4.0)
        self.assertEqual(Calculation.objects.first().result, 4.0)

    def test_post_endpoint_addition_negative(self):
        data = {'num1': -1.5, 'num2': -2.5, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -4.0)
        self.assertEqual(Calculation.objects.first().result, -4.0)

    def test_post_endpoint_addition_invalid_number_format(self):
        data = {'num1': 'abc', 'num2': 2.5, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)  # Check for error message for num1
        self.assertEqual(Calculation.objects.count(), 0) # no calc object created

    def test_post_endpoint_addition_number_exceeds_maximum_value(self):
        data = {'num1': 1.7976931348623157E309, 'num2': 2.5, 'operation': 'add'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data) # Ensure error for num1
        self.assertEqual(Calculation.objects.count(), 0) # no calc object created

    def test_post_endpoint_subtraction_positive(self):
        data = {'num1': 10.5, 'num2': 5.25, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.25)
        self.assertEqual(Calculation.objects.first().result, 5.25)

    def test_post_endpoint_subtraction_negative(self):
        data = {'num1': 10.0, 'num2': -5.0, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 15.0)
        self.assertEqual(Calculation.objects.first().result, 15.0)

    def test_post_endpoint_subtraction_invalid_operand1(self):
        data = {'num1': 'abc', 'num2': 5.0, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)  # Check for error message for num1
        self.assertEqual(Calculation.objects.count(), 0) # no calc object created

    def test_post_endpoint_subtraction_missing_operand2(self):
        data = {'num1': 10.0, 'operation': 'subtract'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num2', response.data) # Check for error message for num2
        self.assertEqual(Calculation.objects.count(), 0) # no calc object created

    def test_post_endpoint_multiplication_positive(self):
        data = {'num1': 2.5, 'num2': 4.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)
        self.assertEqual(Calculation.objects.first().result, 10.0)

    def test_post_endpoint_multiplication_negative(self):
        data = {'num1': 3.0, 'num2': -2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -6.0)
        self.assertEqual(Calculation.objects.first().result, -6.0)

    def test_post_endpoint_multiplication_non_numeric_input(self):
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_multiplication_missing_factor1(self):
        data = {'num2': 5.0, 'operation': 'multiply'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_post_endpoint_division_positive(self):
        data = {'num1': 10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)
        self.assertEqual(Calculation.objects.first().result, 5.0)

    def test_post_endpoint_division_negative(self):
        data = {'num1': -10.0, 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], -5.0)
        self.assertEqual(Calculation.objects.first().result, -5.0)

    def test_post_endpoint_division_by_zero(self):
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("error", response.data)
        self.assertEqual(response.data["error"], "Cannot divide by zero.")

    def test_post_endpoint_division_invalid_dividend(self):
        data = {'num1': 'abc', 'num2': 2.0, 'operation': 'divide'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('num1', response.data)

    def test_delete_endpoint_clear_calculator(self):
        Calculation.objects.create(result=15.0)
        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.first().result, 0.0)

    def test_delete_endpoint_clear_calculator_already_cleared(self):
        response = self.client.delete(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)