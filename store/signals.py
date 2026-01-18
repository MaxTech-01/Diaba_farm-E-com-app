from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Profile

User = get_user_model()


@receiver(post_save, sender=User)
def create_profile(instance, created, **kwargs):  # Added 'sender'
    if created:
        # Safest method to prevent duplicate creation
        Profile.objects.get_or_create(user=instance)
