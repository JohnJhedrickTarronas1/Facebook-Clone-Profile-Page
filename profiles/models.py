from django.db import models
from django.templatetags.static import static


class Profile(models.Model):
    full_name = models.CharField(max_length=100, default="Your Name")
    bio = models.CharField(max_length=150, blank=True)
    works_at = models.CharField(max_length=100, blank=True)
    lives_in = models.CharField(max_length=100, blank=True)
    profile_picture = models.ImageField(upload_to="profile_pics/", blank=True)
    cover_photo = models.ImageField(upload_to="cover_photos/", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.full_name

    @property
    def avatar_url(self):
        if self.profile_picture:
            return self.profile_picture.url  # media file
        return static("images/default-avatar.svg")  # static file

    @property
    def cover_url(self):
        if self.cover_photo:
            return self.cover_photo.url
        return static("images/default-cover.svg")
