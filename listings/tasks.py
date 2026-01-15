from celery import shared_task
from .models import Listing


@shared_task
def mark_unavailable_listings():
    """
    Example background task:
    Marks all listings with price 0 as unavailable
    """
    updated_count = Listing.objects.filter(price_per_night=0).update(
        available=False
    )
    return f"{updated_count} listings marked as unavailable"
