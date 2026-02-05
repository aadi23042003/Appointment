from django.contrib import admin
from .models import *
from adminapp.models import * 
# Register your models here.
admin.site.register(Enquiry)
admin.site.register(LoginInfo)
admin.site.register(StaffInfo)
admin.site.register(Slot)
admin.site.register(Appointment)
admin.site.register(Final)