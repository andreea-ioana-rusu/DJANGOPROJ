# pages/urls.py
from django.urls import path
from .views import counter_page

urlpatterns = [
    path("", counter_page, name="counter"),  # when someone visits '/', call counter_page
]

