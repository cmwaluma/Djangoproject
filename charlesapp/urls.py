from django.urls import path # type: ignore
from charlesapp import views

urlpatterns = [
    path('', views.home, name='index'),
    path('about_us/', views.about_us, name='about_us'),
    path('contact_us/', views.contact_us, name='contact_us'),


]