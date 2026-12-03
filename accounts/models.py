from django.db import models
from django.contrib.auth.models import User


class LoginNotification(models.Model):

    user=models.ForeignKey(User,on_delete=models.CASCADE)
    email=models.EmailField()
    message=models.TextField()
    scheduled_at=models.DateTimeField()
    is_sent=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
