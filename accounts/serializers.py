from rest_framework import serializers
from accounts.models import LoginNotification


class LoginNotificationSerializer(serializers.ModelSerializer):

    class Meta:
        model=LoginNotification
        fields='__all__'