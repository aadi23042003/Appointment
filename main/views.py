from typing_extensions import final
from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages
from adminapp.models import *
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from django.views.decorators.cache import cache_control
from django.core.mail import send_mail,EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags

# Create your views here.

import razorpay

# Create your views here.
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
# Create your views here.
def index(request):
    
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        enq=Enquiry(name=name,email=email,phone=phone,subject=subject,message=message)
        enq.save()
        messages.success(request,'Enquiry Added')
        return redirect('contact')
    return render(request,'contact.html')
def adminlog(request):
    if request.method=="POST":
        uusername=request.POST.get('username')
        ppassword=request.POST.get('password')
        try:
            admin=LoginInfo.objects.get(username=uusername,password=ppassword,usertype='admin')
            if admin is not None:
                request.session['adminid']=uusername
                messages.success(request,'Welcome Admin !')
                return redirect('admindash')
        except LoginInfo.DoesNotExist:
            messages.error(request,"Invalid Details!")
            return redirect('adminlog')
    return render(request,'adminlog.html')
def staff(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        try:
            staff=LoginInfo.objects.get(username=username,password=password,usertype='staff')
            
            if staff is not None:
                request.session['staffid']=username
                messages.success(request,'Welcome Staff!')
                return redirect('staffdashboard')
        except LoginInfo.DoesNotExist:
            messages.error(request,'Invalid Details')
            return redirect('staff')
    return render(request,'staff.html')
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def book(request):
    context={}
    if request.method=="POST":
        date=request.POST.get('date')
        slots=Slot.objects.filter(date=date,count__gt=0)
        context={
            'slots':slots,
            'date':date,
        }
    return render(request,'book.html',context)
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
def userdetailsform(request,id):
    if request.method=="POST":
        name=request.POST.get('name')
        age=request.POST.get('age')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        
        slot=Slot.objects.get(id=id)
        appoint=Appointment(name=name,age=age,email=email,phone=phone,address=address,date=slot.date,time=slot.starttime)
        appoint.save() 
        context={
            'appoint':appoint,
            'slot':slot,
        }
        appointt=Final(name=name,age=age,email=email,phone=phone,address=address,date=slot.date,time=slot.starttime,appointment_number=appoint.appointment_number)
        appointt.paid=True
        appointt.save() 
        slot.count=slot.count-1
        slot.save()
        contextt = {
        'final':appointt,
        }
        html_message = render_to_string('email.html', contextt)
        plain_message = strip_tags(html_message)
        send_mail(
        subject='Appointment Confirmation',
        message=plain_message, # This is the plain text version
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[contextt['final'].email], # The recipient's email address
        html_message=html_message, # This is the HTML version
        fail_silently=False,
        )
        messages.success(request,'Booked Successfully')
        return render(request,'success.html',{
        'final':appointt,
        })
        
    return render(request,'userdetailsform.html')
@cache_control(no_cache=True, no_store =True,must_revalidate=True)
@csrf_exempt
def paymentsuccess(request):
    return render(request,'paymentsuccess.html')

    
    
    
    

        
    
        
    
        
    
    
    
    
    