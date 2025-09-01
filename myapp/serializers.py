from .models import Task #model to serialize
from rest_framework import serializers

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model=Task #model to serialize
        fields='__all__' #all fields