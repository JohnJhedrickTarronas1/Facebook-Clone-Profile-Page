from django import forms
from django.core.files.uploadedfile import UploadedFile

from .models import Profile

MAX_MB = 5


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["full_name", "bio", "works_at", "lives_in", "profile_picture", "cover_photo"]
        widgets = {
            "profile_picture": forms.FileInput(attrs={"accept": "image/*"}),
            "cover_photo": forms.FileInput(attrs={"accept": "image/*"}),
        }

    def _check_size(self, name):
        image = self.cleaned_data.get(name)
        if isinstance(image, UploadedFile) and image.size > MAX_MB * 1024 * 1024:
            raise forms.ValidationError(f"Choose an image that is {MAX_MB} MB or smaller.")
        return image

    def clean_profile_picture(self):
        return self._check_size("profile_picture")

    def clean_cover_photo(self):
        return self._check_size("cover_photo")
