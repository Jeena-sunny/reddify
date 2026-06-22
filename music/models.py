from django.db import models

# Create your models here.
from django.db import models

from django.db import models
from django.contrib.auth.models import AbstractUser
import random


class CustomUser(AbstractUser):
    phone = models.CharField(max_length=11)
    role = models.CharField(max_length=100)
    gender = models.CharField(max_length=11)

    is_verified = models.BooleanField(default=False)
    otp = models.CharField(max_length=11, null=True)


class Category(models.Model):
    name = models.CharField(max_length=100)
    discription = models.CharField(max_length=100)
    image = models.ImageField(upload_to='categories')

    def __str__(self):
        return self.name

class Artist(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='artists/')

    def __str__(self):
        return self.name


class Song(models.Model):
    title = models.CharField(max_length=200)
    artist = models.ForeignKey(Artist, on_delete=models.CASCADE, related_name='songs')
    lyricist= models.CharField(max_length=200)
    music = models.CharField(max_length=200)
    composer = models.CharField(max_length=200)
    song_image = models.ImageField(upload_to='songs/')
    description = models.CharField(max_length=100)
    audio = models.FileField(upload_to='audios/')
    category = models.ForeignKey('Category', on_delete=models.CASCADE, related_name='songs')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title