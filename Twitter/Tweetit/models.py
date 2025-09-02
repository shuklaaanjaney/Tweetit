from django.db import models
from django.contrib.auth.models import User
from django.core.validators import FileExtensionValidator
# from django.utils import timezone
# from datetime import timedelta


# Create your models here.

class Tweet(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(max_length=280, blank=True, null=True)

    # Media support
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    video = models.FileField(
        upload_to='videos/',
        blank=True,
        null=True,
        validators=[FileExtensionValidator(allowed_extensions=['mp4', 'mov', 'avi', 'mkv'])]
    )
    video_thumbnail = models.ImageField(upload_to='thumbnails/', blank=True, null=True)
    video_description = models.TextField(blank=True, null=True)

    # Likes
    likes = models.ManyToManyField(User, related_name="liked_tweets", blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return f"{self.user.username} - {self.text[:30] if self.text else 'Media Tweet'}"


class Comment(models.Model):
    tweet = models.ForeignKey(Tweet, on_delete=models.CASCADE, related_name="comments")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField(max_length=280)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} on {self.tweet.id}: {self.text[:30]}"



class Notification(models.Model):
    sender = models.ForeignKey(User, related_name="sent_notifications", on_delete=models.CASCADE)
    receiver = models.ForeignKey(User, related_name="notifications", on_delete=models.CASCADE)
    message = models.CharField(max_length=255)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender} -> {self.receiver}: {self.message}"











   
   


