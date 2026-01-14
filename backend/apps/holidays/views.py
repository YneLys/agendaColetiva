from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .services import get_holidays
from .serializers import HolidaySerializer


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_holidays(request):
    """
    Get holidays for a specific year and country.
    
    Query params:
    - year: Year (default: current year)
    - country: Country code (default: BR)
    - region: State/region (optional)
    """
    from datetime import datetime
    
    year = int(request.query_params.get('year', datetime.now().year))
    country = request.query_params.get('country', 'BR')
    region = request.query_params.get('region', None)
    
    holidays = get_holidays(year=year, country=country, region=region)
    serializer = HolidaySerializer(holidays, many=True)
    
    return Response(serializer.data)
