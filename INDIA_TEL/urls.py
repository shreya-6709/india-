from django.urls import path
from INDIA_TEL import views
    
urlpatterns = [
    path("Hyderabad/", views.Hyderabad, name="Hyderabad"),
    path("warangal/", views.Warangal, name="Warangal")
]