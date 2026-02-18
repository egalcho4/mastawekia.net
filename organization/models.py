from django.db import models
from django.contrib.auth.models import User
from base.models import *
#from ckeditor.fields import RichTextField
from django_ckeditor_5.fields import CKEditor5Field
from datetime import date
from users.models import Chapa_Data
from django.utils import timezone

import os
class Organ(models.Model):
    name_of_org=models.CharField(max_length=255,null=True)
    size_org=models.CharField(max_length=255,null=True)
    need_us_form=models.BooleanField(default=False,null=True)
    activ=models.BooleanField(default=False,null=True)
    def __str__(self):
        return self.name_of_org
class Bid_catagory(models.Model):
    title=models.CharField(max_length=255,null=True)
    data=models.DateTimeField(auto_now=True)
    description=models.TextField(null=True)
    def __str__(self):
        return self.title
Reg_CHOICE =( 
    ("addis abeba","addis abeba"),
    ("Oromia", "Oromia"), 
    ("Amhara", "Amhara"), 
    ("Tigray", "Tigray"), 
    ("Somalia", "Somalia"), 
    ("Afar", "Afar"),
    ("Sidama","Sidama"),
    ("south centeral","South centeral"),
    ("Ganbela","Gambela"),
    ("diredawa","diredawa"),
    
    
) 


class Chereta(models.Model):
    OPEN = 'open'
    CLOSED = 'closed'
    AWARDED = 'awarded'
    CANCELLED = 'cancelled'
    
    STATUS_CHOICES = [
        (OPEN, 'Open'),
        (CLOSED, 'Closed'),
        (AWARDED, 'Awarded'),
        (CANCELLED, 'Cancelled'),
    ]
    title=models.CharField(max_length=255,null=True)
    categor = models.ManyToManyField(Bid_catagory)
    budget = models.DecimalField(max_digits=12, decimal_places=2,null=True)
    published_date = models.DateTimeField(default=timezone.now)
    closing_date = models.DateTimeField(null=True)
    description = CKEditor5Field('description', config_name='extends',blank=True,null=True) 
    close_at=models.DateTimeField(null=True)
    contact_person = models.CharField(max_length=100,null=True,blank=True)
    contact_email = models.EmailField(null=True,blank=True)
    contact_phone = models.CharField(max_length=20,null=True,blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='tender')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    requirements=models.TextField(null=True)
    notification_sent = models.BooleanField(default=False)
    
   
    org=models.ForeignKey(Company,on_delete=models.CASCADE,null=True)
    
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default=OPEN)
    loc=models.ForeignKey(Location,on_delete=models.DO_NOTHING,null=True)
    location=models.CharField(max_length=255,null=True,choices=Reg_CHOICE)
    state=models.CharField(max_length=255,default="open")
    premium_bid=models.BooleanField(default=True)
    #closing_date,loc,status,title,categor,budget,description,contact_person,contact_email,contact_phone,org
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title
    
    @property
    def days_left(self):
        delta = self.closing_date - timezone.now()
        return delta.days if delta.days > 0 else 0
    
    #open_time,close_time,open_at,close_at,opened_by,posted_at,posted_by,description,locat,location,cat
    def __str__(self):
        return self.title


def upload_to(instance, filename):
    return f'uploads/{instance.id}/{filename}'

class UploadedFile(models.Model):
    chareta = models.ForeignKey(Chereta, on_delete=models.CASCADE,null=True)
    file = models.FileField(upload_to=upload_to)
    original_name = models.CharField(max_length=255)
    file_size = models.IntegerField()
    content_type = models.CharField(max_length=100)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.original_name
class Saved_bids(models.Model):
    title=models.CharField(max_length=255,null=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    bid=models.ForeignKey(Chereta,on_delete=models.CASCADE,null=True)
    saved_at = models.DateTimeField(auto_now_add=True,null=True)
    
    @property
    def is_past_due(self):
        if date.today() > self.close_at.date():
            
            return True
        return False
    class Meta:
        unique_together = ('user', 'bid')
      
class Sub_bid(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    bid=models.ForeignKey(Chereta,on_delete=models.CASCADE,null=True)
    cata=models.ForeignKey(Bid_catagory,on_delete=models.CASCADE,null=True)
    locat=models.CharField(max_length=255,null=True)
    location=models.ForeignKey(Location,on_delete=models.DO_NOTHING,null=True)
    chapa=models.ForeignKey(Chapa_Data,on_delete=models.DO_NOTHING,null=True)
class Register_bid(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    chereta=models.ForeignKey(Chereta,on_delete=models.CASCADE,null=True)
    at=models.DateTimeField(auto_now=True)
class Post_advert(models.Model):
    title=models.CharField(max_length=255,null=True)
    descr=CKEditor5Field('Content', config_name='default')
    dat=models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title
class Plane_selected(models.Model):
    typ=models.IntegerField(null=True)
    amount=models.IntegerField(null=True)
    status=models.CharField(max_length=100,null=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    ref=models.CharField(max_length=100,null=True)
    un_ref=models.CharField(max_length=100,null=True)
class Schedule(models.Model):
    name=models.CharField(max_length=255,null=True)
    def __str__(self):
        return self.name
class Requirements(models.Model):
    tender = models.ForeignKey(Chereta, on_delete=models.CASCADE, related_name='requirement')
    description = models.CharField(max_length=200)
    
    def __str__(self):
        return self.description

class Documents(models.Model):
    tender = models.ForeignKey(Chereta, on_delete=models.CASCADE, related_name='document')
    name = models.CharField(max_length=200)
    file = models.FileField(upload_to='tender_documents/')
    size = models.CharField(max_length=20, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def save(self, *args, **kwargs):
        # Calculate file size before saving
        if self.file:
            size = self.file.size
            if size < 1024:
                self.size = f"{size} bytes"
            elif size < 1024 * 1024:
                self.size = f"{size/1024:.1f} KB"
            else:
                self.size = f"{size/(1024*1024):.1f} MB"
            self.name=self.file.name
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name
class Subscribe(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    catagories=models.ManyToManyField(Bid_catagory)
    
    location=models.ManyToManyField(Location)
    departiment=models.ManyToManyField(Departiment)
    education=models.ManyToManyField(Education_level)
    start_date = models.DateTimeField(auto_now_add=True,null=True)
    #'location','departiment','education'
    #'catagories','location'


    def __str__(self):
        return f"{self.user.username}"
class Notification(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    typ=models.CharField(max_length=255,null=True)
    title=models.CharField(max_length=255,null=True)
    url=models.CharField(max_length=255,null=True),
    at=models.DateField(default=timezone.now)
    seen=models.CharField(max_length=20,default="new")



