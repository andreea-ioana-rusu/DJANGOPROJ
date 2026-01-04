from django.urls import path
from . import views # import our view functions

urlpatterns = [
    path("", views.home, name="home"), # "/" -> home page
    path("about/", views.about, name="about"), # "/about/" -> about page
    path("increment/", views.increment, name="increment"), # POST-only action
]