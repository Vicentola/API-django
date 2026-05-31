from django.urls import path
from . import views

urlpatterns = [
    path('precos/', views.get_precos, name='get_precos'),
]