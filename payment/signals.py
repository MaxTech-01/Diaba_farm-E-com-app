from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import ShippingAddress

User = get_user_model()


@receiver(post_save, sender=User)
def create_shipping_address(instance, created, **kwargs):
    if created:
        # Use .create() and provide default values for ALL required fields
        ShippingAddress.objects.create(
            shipping_user=instance,
        )
