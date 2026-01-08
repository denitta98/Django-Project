

# Create your models here.


# models.py
from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractUser



class Document(models.Model):
    Product_name = models.CharField(max_length=150)
    uploaded_file = models.FileField(upload_to='uploads/')   # folder: MEDIA_ROOT/uploads/
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Product_name


class Profile(models.Model):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('expert', 'Expert'),
        ('manager', 'Manager'),
    )
    user=models.OneToOneField(User,on_delete = models.CASCADE,related_name='profile')
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,

    )

    def __str__(self):
        return self.user.username


