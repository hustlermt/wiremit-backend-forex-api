from django.shortcuts import render

from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from .models import Rate
from .utils import fetch_forex_rates
from django.utils import timezone


@api_view(['POST'])
def signup(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)

    user = User.objects.create(
        username=username,
        password=make_password(password)
    )
    return Response({'message': 'User created successfully'}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_rates(request):
    rates = fetch_forex_rates()
    for pair, value in rates.items():
        Rate.objects.create(currency_pair=pair, rate=value, timestamp=timezone.now())
    return Response(rates)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_rate_by_currency(request, currency):

    currency = currency.upper()
    try:
        latest_rate = Rate.objects.filter(currency_pair=currency).latest('timestamp')
        return Response({
            "currency_pair": latest_rate.currency_pair,
            "rate": latest_rate.rate,
            "timestamp": latest_rate.timestamp
        })
    except Rate.DoesNotExist:
        return Response(
            {"error": f"No rates found for {currency}"},
            status=status.HTTP_404_NOT_FOUND
        )
    

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_historical_rates(request):

    rates = Rate.objects.all().order_by('-timestamp')
    data = [
        {
            "currency_pair": rate.currency_pair,
            "rate": rate.rate,
            "timestamp": rate.timestamp
        }
        for rate in rates
    ]
    return Response(data)


