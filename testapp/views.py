from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Calculation
from .serializers import CalculationSerializer, CalculationInputSerializer
from django.shortcuts import get_object_or_404

class CalculatorAPIView(APIView):
    """
    API view for performing calculations and managing the calculator state.
    """
    def get(self, request):
        """
        Gets the current result.
        """
        calculation = Calculation.objects.first()
        if not calculation:
            calculation = Calculation.objects.create()
        serializer = CalculationSerializer(calculation)
        return Response(serializer.data)

    def post(self, request):
        """
        Performs a calculation based on the provided input.
        """
        serializer = CalculationInputSerializer(data=request.data)
        if serializer.is_valid():
            num1 = serializer.validated_data['num1']
            num2 = serializer.validated_data['num2']
            operation = serializer.validated_data['operation']

            calculation = Calculation.objects.first()
            if not calculation:
                calculation = Calculation.objects.create()

            try:
                if operation == 'add':
                    result = num1 + num2
                    display_string = f"{num1} + {num2} = {result}"
                elif operation == 'subtract':
                    result = num1 - num2
                    display_string = f"{num1} - {num2} = {result}"
                elif operation == 'multiply':
                    result = num1 * num2
                    display_string = f"{num1} * {num2} = {result}"
                elif operation == 'divide':
                    if num2 == 0:
                        return Response({"error": "Cannot divide by zero."}, status=status.HTTP_400_BAD_REQUEST)
                    result = num1 / num2
                    display_string = f"{num1} / {num2} = {result}"
                else:
                    return Response({"error": "Invalid operation."}, status=status.HTTP_400_BAD_REQUEST)

                calculation.result = result
                calculation.save()
                response_data = {
                    "result": result,
                    "display_string": display_string
                }

                return Response(response_data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        """
        Clears the calculator state (sets the result to 0.0).
        """
        calculation = Calculation.objects.first()
        if calculation:
            calculation.result = 0.0
            calculation.save()
            return Response({"message": "Calculator cleared."}, status=status.HTTP_204_NO_CONTENT)
        else:
            return Response({"message": "Calculator already cleared."}, status=status.HTTP_204_NO_CONTENT)