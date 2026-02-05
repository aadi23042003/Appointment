

# Create your models here.
# Create your models here.
# your_app/models.py

import uuid
from django.db import models

class Slot(models.Model):
    """
    Represents a single time slot that can be booked.
    """
    date=models.DateField(null=True,blank=True)
    starttime = models.TimeField(null=True,blank=True)
    endtime = models.TimeField(null=True,blank=True)
    count=models.PositiveIntegerField(null=True,blank=True)
    

    def __str__(self):
        return f"{self.date.strftime('%D:%M:%Y')} - {self.starttime.strftime('%H:%M')} - {self.endtime.strftime('%H:%M')}"

class Appointment(models.Model):
    """
    Represents a booked appointment by a user.
    """
    # Basic user info; you can link this to Django's User model if you have user accounts
    name = models.CharField(max_length=200)
    age=models.PositiveIntegerField(null=True)
    email = models.EmailField(max_length=100,null=True,blank=True)
    phone=models.IntegerField(null=True)
    address=models.CharField(null=True,blank=True,max_length=200)
    date=models.DateField(max_length=50,null=True)
    time=models.TimeField(null=True)
    
    paid=models.BooleanField(default=False)
    # The slot this appointment is booked for
    
    
    # The unique appointment number
    appointment_number = models.CharField(max_length=20, unique=True, blank=True)
    
    booked_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Generate a unique appointment number only when creating a new appointment
        if not self.appointment_number:

            # Generates something like: APT-5C9A1B2E
            self.appointment_number = f"APT-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Appointment {self.appointment_number} for {self.name}"
class Final(models.Model):
    name = models.CharField(max_length=200)
    age=models.PositiveIntegerField()
    email = models.EmailField(max_length=100,null=True,blank=True)
    phone=models.IntegerField()
    address=models.CharField(null=True,blank=True,max_length=200)
    date=models.DateField(max_length=50)
    time=models.TimeField()
    
    paid=models.BooleanField()
    # The slot this appointment is booked for
    
    
    # The unique appointment number
    appointment_number = models.CharField(max_length=20, unique=True)
    
    booked_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f"Appointment {self.appointment_number} for {self.name}"