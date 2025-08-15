from .utils import fetch_forex_rates
from .models import Rate
from django.utils import timezone

def update_rates():
    rates = fetch_forex_rates()
    for pair, value in rates.items():
        Rate.objects.create(currency_pair=pair, rate=value, timestamp=timezone.now())
    print("Rates updated successfully!")
