from django.db import models
from django.contrib.auth import get_user_model
from music.models import Song

User = get_user_model()


class Playlist(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )
    name = models.CharField(max_length=200)

    songs = models.ManyToManyField(
        Song,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


from django.db import models

# Create your models here.
