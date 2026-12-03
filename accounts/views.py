from django.contrib.auth import authenticate
from django.utils import timezone
from datetime import timedelta
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.permissions import IsAuthenticated
from .models import LoginNotification
from .serializers import LoginNotificationSerializer


class LoginView(APIView):

    def post(self, request):

        username=request.data.get('username')
        password=request.data.get('password')
        user=authenticate(
            username=username,
            password=password
        )

        if user is not None:

            token,created=Token.objects.get_or_create(user=user)

            notification=LoginNotification.objects.create(
                user=user,
                email=user.email,
                message="You have successfully logged in!",
                scheduled_at=timezone.now() + timedelta(hours=1)
            )

            serializer=LoginNotificationSerializer(notification)

            return Response({
                'message': 'Login successful',
                'token': token.key,
                'notification': serializer.data
            }, status=status.HTTP_200_OK)

        return Response({
            'message': 'Invalid username or password'
        }, status=status.HTTP_401_UNAUTHORIZED)



class LoginNotificationListView(ListAPIView):

    queryset=LoginNotification.objects.all()
    serializer_class=LoginNotificationSerializer
    permission_classes=[IsAuthenticated]