from django.urls import path
from . import views
urlpatterns=[
    path('dashboard/',views.staffdashboard,name='staffdashboard'),
    path('stafflogout/',views.stafflogout,name='stafflogout'),
    path('viewstaff/',views.viewstaff,name='viewstaff'),
    path('editstaffprofile/',views.editstaffprofile,name='editstaffprofile'),
    path('changestaffpassword/',views.changestaffpassword,name='changestaffpassword'),
    path('viewappointment/',views.viewappointment,name='viewappointment'),
    path('search/',views.search,name='search'),
]