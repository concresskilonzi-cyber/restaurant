from django.urls import path
from mylife import views

urlpatterns = [
    path('',views.home,name='myhome'),
    path('starterpage/',views.start,name='start'),
]