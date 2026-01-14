import requests
from datetime import datetime
from django.utils import timezone
from .models import Holiday


def fetch_holidays_brasil(year, state=None):
    """
    Fetch Brazilian holidays from a public API.
    Using calendario.com.br API (free, no auth required)
    """
    try:
        url = f"https://brasilapi.com.br/api/feriados/v1/{year}"
        if state:
            url = f"{url}?estado={state}"
        
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        holidays = []
        for item in data:
            holiday, created = Holiday.objects.get_or_create(
                country='BR',
                region=state or '',
                date=datetime.strptime(item['date'], '%Y-%m-%d').date(),
                defaults={'name': item['name']}
            )
            holidays.append(holiday)
        
        return holidays
    except Exception as e:
        # Fallback: return cached holidays if API fails
        return Holiday.objects.filter(
            country='BR',
            region=state or '',
            date__year=year
        )


def get_holidays(year, country='BR', region=None):
    """
    Get holidays for a year, fetching from API if not cached.
    """
    # Check if we already have holidays for this year
    holidays = Holiday.objects.filter(
        country=country,
        region=region or '',
        date__year=year
    )
    
    if not holidays.exists():
        # Fetch from API
        if country == 'BR':
            holidays = fetch_holidays_brasil(year, region)
        else:
            # For other countries, you'd implement similar functions
            holidays = []
    
    return holidays
