from django.urls import path
from .views import signup, get_rates, get_rate_by_currency, get_historical_rates

urlpatterns = [
    path('signup/', signup, name='signup'),
    path('rates/', get_rates, name='get_rates'),
    path('rates/<str:currency>/', get_rate_by_currency, name='get_rate_by_currency'),
    path('historical/rates/', get_historical_rates, name='get_historical_rates'),
    # path('rates/<str:currency>/', views.get_rate_by_currency, name='get_rate_by_currency'),
    # path('historical/rates/', views.get_historical_rates, name='get_historical_rates'),
]
