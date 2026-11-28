from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ProfileForm
from .models import Profile


def profile_view(request):
    profile, _ = Profile.objects.get_or_create(pk=1)

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect("profile")
    else:
        form = ProfileForm(instance=profile)

    return render(request, "profiles/profile.html", {"profile": profile, "form": form})
