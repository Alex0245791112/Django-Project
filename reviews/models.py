from django.db import models
from django.contrib.auth.models import User

class Album(models.Model):
    title = models.CharField(max_length=100)
    artist = models.CharField(max_length=100)
    release_year = models.IntegerField()
    review = models.TextField(blank=True)
    genre = models.CharField(max_length=100, blank=True)
    cover_image = models.ImageField(upload_to='album_covers/', blank=True, null=True)

    def __str__(self):
        return f"{self.title} by {self.artist}"


class Review(models.Model):
    album = models.ForeignKey(Album, related_name='reviews', on_delete=models.CASCADE)
    text = models.TextField()
    rating = models.IntegerField(default=3)  # 1 to 5

def __str__(self):
    return f"{self.rating} stars - {self.album.title}"
