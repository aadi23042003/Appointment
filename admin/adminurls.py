from django.urls import path,include
from . import views
urlpatterns=[
    path('dashboard/',views.admindash,name='admindash'),
]