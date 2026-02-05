from django.shortcuts import render,redirect
from django.contrib import messages
from main.models import *
# Create your views here.
from .models import *
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.views.decorators.cache import cache_control
# This view is for your custom admin panel
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def add_slot(request):
    if 'adminid' not in request.session:
        messages.error(request,'Login First')
        return redirect('adminlog')
    if request.method == 'POST':
        date=request.POST.get('date')
        start=request.POST.get('starttime')
        end=request.POST.get('endtime')
        count=request.POST.get('count')
        slot=Slot(date=date,starttime=start,endtime=end,count=count)
        slot.save()
        messages.success(request,'Slot Added')
        return redirect('addslot')
    return render(request, 'addslot.html')
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def admindash(request):
    if 'adminid' not in request.session:
        messages.error(request,"You are not logged in")
        return redirect('adminlog')
    staf=StaffInfo.objects.all().count()
    app=Final.objects.all().count()
    context={
        'staf':staf,
        'app':app,
    }
    return render(request,'admindash.html',context)
def adminlogout(request):
    if 'adminid' in request.session:
        del request.session['adminid']
        messages.success(request,'You are logged out')
        return redirect('adminlog')
    else:
        return redirect('adminlog')
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def addstaff(request):
    if 'adminid' not in request.session:
        messages.error(request,"You are not logged in")
        return redirect('adminlog')
    if request.method=="POST":
        name=request.POST.get('name')
        username=request.POST.get('username')
        phone=request.POST.get('phone')
        password=request.POST.get('password')
        cpassword=request.POST.get('cpassword')

        if password!=cpassword:
            messages.error(request,'Confirm Password and Password must be same.')
            return redirect('addstaff')
        try:
            staff=LoginInfo.objects.get(username=username,password=password,usertype='staff')
            if staff is not None:
                messages.error(request,'Email Already Exists.')
        except LoginInfo.DoesNotExist:
            staff=LoginInfo(username=username,password=password,usertype='staff')
            stt=StaffInfo(name=name,email=username,phone=phone,login=staff)
            staff.save()
            stt.save()
            messages.success(request,'Staff Added Successfully')
        return redirect('addstaff')

    return render(request,'addstaff.html')
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def managestaff(request):
    if 'adminid' not in request.session:
        messages.error(request,'You are not Logged In')
        return redirect('adminlog')
    adminid=request.session.get('adminid')
    staff=StaffInfo.objects.all()
    context={
        'adminid':adminid,
        'staff':staff,
    }
    return render(request,'managestaff.html',context)
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def deletestaff(request,id):
    if 'adminid' not in request.session:
        messages.error(request,'Session Timed Out')
        return redirect('adminlog')
    adminid=request.session.get('adminid')
    staff=StaffInfo.objects.get(id=id)
    staf=staff.login.username
    stt=LoginInfo.objects.get(username=staf)
    staff.delete()
    stt.delete()
    messages.success(request,'Deleted Successfully')
    return redirect('managestaff')
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def editstaff(request,id):
    if 'adminid' not in request.session:
        messages.error(request,'You are not logged In.')
        return redirect('adminlog')
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        password=request.POST.get('password')
        staff=StaffInfo.objects.get(id=id)
        stt=staff.login
        if name!='':
            staff.name=name
        if email!='':
            stt.username=email
            staff.email=email
        if phone!='':
            staff.phone=phone
        if password!='':
            staff.login.password=password
        stt.save()
        staff.save()
        messages.success(request,'Saved Successfully')
        return redirect('managestaff')
    return render(request,'editstaff.html')
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def enquiry(request):
    if 'adminid' not in request.session:
        messages.error(request,'You are not logged in')
        return redirect('adminlog')
    enquiry=Enquiry.objects.all()
    context={
        'enquiry':enquiry,
    }
    return render(request,'enquiry.html',context)
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def deleteenquiry(request,id):
    if 'adminid' not in request.session:
        messages.error(request,'You are logged out')
        return redirect('adminlog')
    enq=Enquiry.objects.get(id=id)
    enq.delete()
    messages.success(request,'Deleted Successfully')
    return redirect('enquiry')
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def manageappointment(request):
    if 'adminid' not in request.session:
        messages.error(request,'Please Login First')
        return redirect('adminlog')
    app=Final.objects.all()
    context={
        'app':app,
    }
    appp=set()
    if request.method=="GET":
        s=request.GET.get('search')
        try:
            appp=Final.objects.get(appointment_number=s)
            context.update({'appp':appp})
        except Final.DoesNotExist:
            pass
    return render(request,'manageappointment.html',context)
def deleteappointment(request,id):
    if 'adminid' not in request.session:
        messages.error(request,'You are not logged in')
        return redirect('adminlog')
    a=Final.objects.get(id=id)
    a.delete()
    messages.success(request,'Deleted Successfully')
    return redirect('manageappointment')