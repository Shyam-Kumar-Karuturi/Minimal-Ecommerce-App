from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.utils import timezone
from .models import CartItem, Cart


def update_cart_total(cart):
    total = sum(
        item.price * item.quantity for item in cart.cart_items.all()
    )
    cart.total_price = total
    cart.updated_at = timezone.now()
    cart.save(update_fields=["total_price", "updated_at"])


@receiver(post_save, sender=CartItem)
def update_cart_on_save(sender, instance, **kwargs):
    update_cart_total(instance.cart)


@receiver(post_delete, sender=CartItem)
def update_cart_on_delete(sender, instance, **kwargs):
    update_cart_total(instance.cart)
