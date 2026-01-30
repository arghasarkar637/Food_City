from django.urls import path
from core.views import home, menu, tracking, reservation, contact

urlpatterns = [
    path('', home, name='home'),
    path('menu/', menu, name='menu'),
    path('Order-track/', tracking, name='tracking'),
    path('reservation/', reservation, name='reservation'),
    path('contact/', contact, name='contact'),
]