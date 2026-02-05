from django.urls import path
from . import views
urlpatterns=[
    path('',views.admindash,name='admindash'),
    path('adminlogout/',views.adminlogout,name='adminlogout'),
    path('addstaff/',views.addstaff,name='addstaff'),
    path('managestaff/',views.managestaff,name='managestaff'),
    path('deletestaff/<int:id>',views.deletestaff,name='deletestaff'),
    path('editstaff/<int:id>',views.editstaff,name='editstaff'),
    path('enquiry/',views.enquiry,name='enquiry'),
    path('deleteenquiry/<int:id>',views.deleteenquiry,name='deleteenquiry'),
    path('addslot/',views.add_slot,name='addslot'),
    path('manageappointment/',views.manageappointment,name='manageappointment'),
    path('deleteappointment/<int:id>',views.deleteappointment,name='deleteappointment'),
]