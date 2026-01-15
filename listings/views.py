from django.http import JsonResponse
from .models import Listing


def listings_view(request):
    listings = Listing.objects.filter(available=True)

    data = [
        {
            "id": listing.id,
            "title": listing.title,
            "price_per_night": str(listing.price_per_night),
            "location": listing.location,
        }
        for listing in listings
    ]

    return JsonResponse({"listings": data})
