from rest_framework import serializers
from .models import Transaction

class TransactionSerializer(serializers.ModelSerializer):

    class Meta:
        model= Transaction
        fields=['id', 'text', 'amount', 'created_at']
        read_only_field=['id', 'created_at']