from django.urls import path
from . import views
urlpatterns = [
    
    path('',views.index,name='index'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
    path('adminlog/',views.adminlog,name='adminlog'),
    path('staff/',views.staff,name='staff'),
    path('book_appointment/',views.book,name='book'),
    path('paymentsuccess/',views.paymentsuccess,name='success'),
    path('userdetailsform/<int:id>',views.userdetailsform,name='userdetailsform'),
]