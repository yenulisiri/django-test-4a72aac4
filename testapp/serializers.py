from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    """
    Serializer for the Calculation model.
    """
    class Meta:
        model = Calculation
        fields = ['id', 'result']
        read_only_fields = ['id']

class CalculationInputSerializer(serializers.Serializer):
    """
    Serializer for input numbers and operation type.
    """
    num1 = serializers.FloatField()
    num2 = serializers.FloatField()
    operation = serializers.ChoiceField(choices=['add', 'subtract', 'multiply', 'divide'])