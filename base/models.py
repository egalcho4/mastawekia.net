from django.db import models
from datetime import datetime, timedelta
from django.db import models 
#from ckeditor.fields import RichTextField
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
import os
from django.core.files.storage import FileSystemStorage
from django.db.models.signals import pre_delete
from django.dispatch import receiver
from django_ckeditor_5.fields import CKEditor5Field
class CustomFileSystemStorage(FileSystemStorage):
    def _save(self, name, content):
        os.makedirs(os.path.dirname(self.path(name)), exist_ok=True)
        return super()._save(name, content)
typ=models.IntegerField(default=1)
typ.contribute_to_class(User,"typ")
verfied=models.IntegerField(default=False)
verfied.contribute_to_class(User,"verfied")
em_verfied=models.IntegerField(default=0,null=True)
em_verfied.contribute_to_class(User,"em_verfied")
phone=models.IntegerField(null=True)
phone.contribute_to_class(User,"phone")
uid=models.CharField(max_length=255,null=True)
uid.contribute_to_class(User,"uid")
#cv=models.IntegerField(default=0,null=True)
#cv.contribute_to_class(User,"cv")
image=models.TextField(null=True)
image.contribute_to_class(User,"image")
py_conf=models.TextField(null=True)
py_conf.contribute_to_class(User,"py_conf")
#User._meta.get_field('email')._unique = True
otp=models.CharField(max_length=255,null=True)
otp.contribute_to_class(User,"otp")
chat_id=models.CharField(max_length=255, null=True)
chat_id.contribute_to_class(User,"chat_id")
sub_id=models.CharField(max_length=255,null=True)
sub_id.contribute_to_class(User,"sub_id")
profetion=models.CharField(max_length=255,null=True)
profetion.contribute_to_class(User,"profetion")
industry=models.CharField(max_length=255,null=True)
industry.contribute_to_class(User,"industry")
promoted_by=models.CharField(max_length=255,null=True,default="0")
promoted_by.contribute_to_class(User,"promoted_by")
promo_given=models.CharField(max_length=255,null=True,default="not")
promo_given.contribute_to_class(User,"promo_given")

class Promotion(models.Model):
    promoter=models.ForeignKey(User,on_delete=models.DO_NOTHING,null=True, related_name="promoter")
    promoted=models.ForeignKey(User,on_delete=models.DO_NOTHING,null=True,related_name="promoted")
    date=models.DateField(default=timezone.now)
    typ=models.IntegerField(null=True)
class GainByPromotion(models.Model):
    user=models.ForeignKey(User,on_delete=models.DO_NOTHING,null=True)
    amount=models.DecimalField(max_digits=15,decimal_places=4,null=True,default=0)
    withdraw_amount=models.DecimalField(max_digits=15,decimal_places=4,null=True,default=0)
    dete=models.DateTimeField(auto_now_add=True)
    update=models.DateTimeField(auto_now=True)
class User_skill(models.Model):
    skill=models.CharField(max_length=255,null=True)
    level=models.IntegerField(null=True)
    user=models.ForeignKey(User,on_delete=models.DO_NOTHING,null=True)
    def __str__(self):
        return f"{self.skill} of user {self.user.first_name},{self.user.last_name}"
class UserResume(models.Model):
    cv_file=models.FileField(upload_to="user_cv/",storage=CustomFileSystemStorage(),null=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)

@receiver(pre_delete, sender=UserResume)
def delete_file(sender, instance, **kwargs):
    if instance.cv_file:
        if os.path.isfile(instance.cv_file.path):
            os.remove(instance.cv_file.path)
    
class Company(models.Model):
    TYP=(("3","Bid/Tender related"),("4","Job related"))
    INDUSTRY=(("","Select Industry"),("tech","Technology"),("finance","Finance"),("healthcare","Healthcare"),("education","Education"),("other","Other"))
    SIZE_CHOOSE=(("1","1-10 employee"),("100","10-1000 employee"),("1000","1000-10000 employee"),("10000","10,000-100,000 employee"))
    title=models.CharField(max_length=255,null=True)
    industry=models.CharField(max_length=255,null=True,choices=INDUSTRY)
    logo=models.TextField(null=True)
    description=models.TextField(null=True)
    size=models.CharField(max_length=255,null=True,choices=SIZE_CHOOSE)
    website=models.CharField(max_length=255,null=True)
    link=models.SlugField(null=True)
    type=models.CharField(max_length=255,null=True)
    logo_image=models.ImageField(upload_to="company_logo",null=True,storage=CustomFileSystemStorage())
    location=models.CharField(max_length=255,null=True)
    is_active=models.BooleanField(default=True)
    aproved=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    update_at=models.DateTimeField(auto_now=True)
    email=models.EmailField(null=True)
    contact_person=models.CharField(max_length=255,null=True)
    job_title=models.CharField(max_length=255,null=True)
    country=models.CharField(max_length=255,null=True,default="ETHIOPIA")
    city=models.CharField(max_length=255,null=True)
    zipcode=models.CharField(max_length=255,null=True)
    state=models.CharField(max_length=255,null=True)
    founded=models.IntegerField(null=True)
    phone=models.CharField(max_length=100,null=True)
    lokingfor=models.CharField(max_length=100,null=True,choices=TYP)
    password=models.CharField(max_length=255,null=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True,related_name="comp")
    def __str__(self):
        return self.title
    #contact_person,job_title,country,city,zipcode,state,founded
    #'title','description','size','link','type','logo_image','location'
@receiver(pre_delete, sender=Company)
def delete_company(sender, instance, **kwargs):
    if instance.logo_image:
        if os.path.isfile(instance.logo_image.path):
            os.remove(instance.logo_image.path)
class Location(models.Model):
    title=models.CharField(max_length=255,null=True,unique=True)
    description=models.TextField(null=True)
    def __str__(self):
        return self.title
class Departiment(models.Model):
    title=models.CharField(max_length=255,null=True)
    catagory=models.CharField(max_length=255,null=True)
    decription=models.TextField(null=True)
    def __str__(self):
        return self.title
# Create your models here.
#'name','description'
class Catagories(models.Model):
    name=models.CharField(max_length=255,null=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    created_at=models.DateTimeField(auto_now=True,null=True)
    is_active=models.BooleanField(default=True,null=True)
    description=models.TextField(null=True)
    departiment=models.ManyToManyField(Departiment)
    n_of_job=models.IntegerField(null=True,default=0)
    def __str__(self):
        return self.name

TYPE_CHOOSE=(
    ('full time','full time'),
    ('part time','part time'),
    ('freelance','freelance'),
    ('remote','remote')
)
class Education_level(models.Model):
    name=models.CharField(max_length=100,null=True)

    date=models.DateTimeField(auto_now_add=True,null=True)
    def __str__(self):
        return self.name
class Blog(models.Model):
    LEVEL=(("Diploma","Diploma"),("Bachlour's_of_degree","Bachlour's of degree"),("MSc","MSc"),("PHD","PHD"))
    title=models.CharField(max_length=255,null=True)
    descr=models.TextField(null=True)
    text= CKEditor5Field('Description', config_name='extends',blank=True) 
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    posted_at=models.DateTimeField(auto_now_add=True)
    dedline=models.DateTimeField(null=True)
    slug=models.SlugField(null=True)
    company=models.CharField(max_length=255,default="mastawokia.net",null=True)
    company_name=models.ForeignKey(Company,on_delete=models.DO_NOTHING,null=True)
    archived=models.BooleanField(default=False)
    state=models.CharField(max_length=255,default="open")
    catagory=models.ForeignKey(Catagories,on_delete=models.CASCADE,null=True)
    min_expriance=models.IntegerField(null=True)
    position=models.IntegerField(null=True)
    max_expriance=models.IntegerField(null=True)
    location=models.CharField(max_length=255,null=True)
    locat=models.ManyToManyField(Location)
    salary=models.CharField(max_length=255,null=True,default="",blank=True)
    typ=models.CharField(max_length=255,null=True,choices=TYPE_CHOOSE)
    image=models.ImageField(upload_to="blog",null=True,blank=True)
    benefits=CKEditor5Field('benefits', config_name='extends',blank=True) 
    skill_to_have=CKEditor5Field('skill_to_have', config_name='extends',blank=True) 
    requirements=CKEditor5Field('requirements', config_name='extends',blank=True) 
    responsibilitie=CKEditor5Field('responsibility', config_name='extends',blank=True)
    description_only=models.BooleanField(default=False) 
    premium_job=models.BooleanField(default=False)
    departiment=models.ManyToManyField(Departiment)
    notification_sent = models.BooleanField(default=False)
    level=models.ManyToManyField(Education_level)

    #title,descr,text,user,posted_at,dedline,slug,company,company_name,archived,state,catagory,min_expriance,position,max_expriance,location,locat,salary,typ
    #benefits,skill_to_have,requirements,responsibilitie
    def get_absolute_url(self):
        return reverse('base:blog_post')

    def __str__(self):
        return self.title
class JobImage(models.Model):
    image = models.ImageField(upload_to='job/images/',null=True)
    job=models.ForeignKey(Blog,on_delete=models.CASCADE,null=True)
class Upload_FileJob(models.Model):
    job=models.ForeignKey(Blog,on_delete=models.CASCADE,null=True,related_name="job")
    image=models.ImageField(upload_to="blog",storage=CustomFileSystemStorage(),null=True)
    pdf=models.FileField(upload_to="blog/pdf",storage=CustomFileSystemStorage(),null=True)
    
class User_details(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    have_org=models.BooleanField(default=False)
    org_name=models.CharField(max_length=255,null=True)
    catag=models.CharField(max_length=255,null=True)



class Saved_jobs(models.Model):
    title=models.CharField(max_length=255,null=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    job=models.ForeignKey(Blog,on_delete=models.CASCADE,null=True)

class Configuration(models.Model):
    chapa_id=models.TextField(null=True)
    mobile=models.CharField(max_length=100,null=True)
    email=models.CharField(max_length= 100,null=True)
    def __str__(self):
        return self.email
class Bank_account(models.Model):
    logo=models.ImageField(upload_to="bank",storage=CustomFileSystemStorage(),null=True)
    name=models.CharField(max_length=100,null=True)
    number=models.CharField(max_length=255,null=True)
    account_holder=models.CharField(max_length=255,null=True)
    def __str__(self):
        return self.name


    
    

