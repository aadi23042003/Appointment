from django.shortcuts import render,redirect
from django.contrib import messages
from main.models import *
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.views.decorators.cache import cache_control
# Create your views here.
from adminapp.models import *


# Create your views here.

# Create your views here.
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def staffdashboard(request):
    if 'staffid' not in request.session:
        messages.error(request,'You are not logged in')
        return redirect('staff')
    app=Final.objects.all().count()

    return render(request,'staffdashboard.html',{'app':app})
def stafflogout(request):
    if 'staffid' in request.session:
        del request.session['staffid']
        messages.success(request,"Logged out successfully.")
        return redirect('staff')
    else:
        messages.error(request,'Login First')
        return redirect('staff')
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def viewstaff(request):
    if 'staffid' not in request.session:
        messages.error(request,'You are not logged in')
        return redirect('staff')
    staffid=request.session.get('staffid')
    staff=StaffInfo.objects.get(email=staffid)
    context={
        'staff':staff,
        'staffid':staffid,
    }
    return render(request,'viewstaff.html',context)
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def editstaffprofile(request):
    if 'staffid' not in request.session:
        messages.error(request,'You are not logged in')
        return redirect('staff')
    staffid=request.session.get('staffid')
    staff=StaffInfo.objects.get(email=staffid)

    if request.method=="POST":
        name=request.POST.get('name')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        profile=request.FILES.get('profile')
        if name!='':
            staff.name=name
        if phone!='':
            staff.phone=phone
        if address!='':
            staff.address=address
        if profile:
            staff.profile=profile
        staff.save()
        messages.success(request,'Changed Successfully!')
        return redirect('viewstaff')

    return render(request,'editstaffprofile.html')
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def changestaffpassword(request):
    if 'staffid' not in request.session:
        messages.success(request,'You are Not Logged In')
        return redirect('staff')
    if request.method=='POST':
        password=request.POST.get('password')
        npassword=request.POST.get('npassword')
        cpassword=request.POST.get('cpassword')
        staffid=request.session.get('staffid')
        staff=StaffInfo.objects.get(email=staffid)
        if password!=staff.login.password:
            messages.error(request,'Incorrect Old Password')
            return redirect('changestaffpassword')
        if password==npassword:
            messages.error(request,'Old and new password can not be same')
        if npassword!=cpassword:
            messages.error(request,'New Password and Confirm password should be same')
            return redirect('changestaffpassword')
        stt=LoginInfo.objects.get(username=staffid)
        stt.password=npassword
        stt.save()
        messages.success(request,'Changed Successfully')
        return redirect('changestaffpassword')
    return render(request,'changestaffpassword.html')
def viewappointment(request):
    if 'staffid' not in request.session:
        messages.error(request,'Login First!!')
        return redirect('staff')
    app=set()
    search=request.GET.get('search')
    if search:
        try:
            app = Final.objects.get(appointment_number=search)
            messages.success(request,'Appointment Found')
        except:
            messages.error(request,'Not Found')
    return render(request,'viewappointment.html',{'app':app})
def search(request):
    search=request.GET.get('search')
    if search!='':
            try:
                app=Final.objects.get(appointment_number=search)
                context={
                    'app':app,
                }
                messages.success(request,'Appointment Exists.')

                return redirect('viewappointment',id=app.id)
            except Final.DoesNotExist:
                messages.error(request,'No Such Appointment')
                return redirect('viewappointment')
