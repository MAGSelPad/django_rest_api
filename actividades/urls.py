from django.urls import path
from . import views

urlpatterns = [
    path("", views.ActividadesView.as_view(), name="actividades"),
]