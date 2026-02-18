from django.db import models
from django.contrib.auth.models import User
from base.models import Blog
from base.models import *
from django.db import models

from django.utils import timezone
from datetime import timedelta
from django_chapa.models import ChapaTransactionMixin
from django.utils import timezone

class Chapa_Data(ChapaTransactionMixin):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True,related_name="chapa")
    state=models.CharField(max_length=255,null=True,default="CREATED")
    dat=models.DateTimeField(auto_now=True)
    payed_for=models.CharField(max_length=255,null=True,default="subscribe")
    typ=models.IntegerField(null=True)
    sub_m=models.IntegerField(default=0,null=True)
    month=models.IntegerField(default=0,null=True)
    pmethod=models.CharField(max_length=255,null=True,default="chapa")
    sub_day=models.IntegerField(null=True)
    start_date=models.DateTimeField(auto_now_add=True)
    end_date=models.DateField(null=True)
    amount=models.IntegerField(null=True)
    curency=models.CharField(max_length=255,null=True,default="ETB")
    date=models.DateField(default=timezone.now,null=True)
    class Meta:
        unique_together=["user","typ"]
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"
class Payment_through_bank(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    chapa=models.ForeignKey(Chapa_Data,on_delete=models.CASCADE,null=True)
    image=models.ImageField(upload_to="bank",storage=CustomFileSystemStorage(),null=True)
    date=models.DateField(default=timezone.now,null=True)
    payat=models.DateTimeField(auto_now_add=True,null=True)
    apdate=models.DateTimeField(auto_now=True,null=True)
    def __str__(self):
        return f"{self.user.first_name} {self.user.first_name}"

class Education(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True,related_name="education")
    level=models.CharField(max_length=255,null=True)
    school=models.CharField(max_length=255,null=True)
    cgpa=models.FloatField(null=True)
    year_graduate=models.DateField(null=True)
    #'level','school','cgpa','year_graduate'
    
    
    def __str__(self):
         return self.level
    
class Expriance(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    comp_name=models.CharField(max_length=255,null=True)
    job_title=models.CharField(max_length=255,null=True)
    start_date=models.DateField(null=True)
    end_date=models.DateField(null=True)
    detail=models.TextField(null=True)
    #comp_name,job_title,start_date,end_date,detail
    def __str__(self):
         return self.comp_name
class Skill(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    name=models.CharField(max_length=255,null=True)
    level=models.CharField(max_length=255,null=True)
class User_profile(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    fname=models.CharField(max_length=255,null=True)
    lname=models.CharField(max_length=255,null=True)
    phone=models.CharField(max_length=255,null=True)
    email=models.CharField(max_length=255,null=True)
    adreess=models.CharField(max_length=255,null=True)
    current_position=models.CharField(max_length=255,null=True)
    experience=models.CharField(max_length=255,null=True)
    education=models.CharField(max_length=255,null=True)
    availability=models.CharField(max_length=255,null=True)
    #'fname','lname','phone','email','adress','current_position','experience','education','availability'
    def __str__(self):
        return self.fname



class Project(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    title=models.CharField(max_length=255,null=True)
    description=models.TextField(null=True)
    
        
class User_cv(models.Model):
     cv_name=models.CharField(max_length=255,null=True)
     user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
     education=models.ManyToManyField(Education)
     current_position=models.CharField(max_length=100,null=True)
     expriance=models.ManyToManyField(Expriance)
     availability=models.CharField(max_length=100,null=True)
     skill=models.ManyToManyField(Skill)
     project=models.ManyToManyField(Project)
class Applid(models.Model):
    applide_by=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    job_applied=models.ForeignKey(Blog,on_delete=models.CASCADE,null=True)
    cv=models.ForeignKey(User_cv,on_delete=models.CASCADE,null=True)
    fname=models.CharField(max_length=255,null=True)
    lname=models.CharField(max_length=255,null=True)
    cgpa=models.CharField(max_length=255,null=True)
    year=models.CharField(max_length=255,null=True)
    collage=models.CharField(max_length=255,null=True)
    appl=models.TextField(null=True)
    field=models.CharField(max_length=255,null=True)
    def __str__(self):
        return self.fname+self.lname
    
class Contact(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    username=models.CharField(max_length=255,null=True)
    message=models.TextField(null=True)
    email=models.EmailField(null=True)
    subject=models.CharField(max_length=255,null=True)
    replay=models.TextField(null=True)
    date=models.DateTimeField(auto_now_add=True,null=True)
    def __str__(self):
        return self.username
class Testimon(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    message=models.TextField(null=True)
    rate=models.IntegerField(null=True)
    date=models.DateTimeField(auto_now_add=True,null=True)

    """def __str__(self):
        return self.fname+" "+self.lname"""
    
class Subscriber(models.Model):
    chat_id = models.CharField(max_length=255, null=True)
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.chat_id
class Agent_gain(models.Model):
    agent=models.ForeignKey(User,on_delete=models.CASCADE,null=True,related_name="agent")
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True,related_name="invited")
    amount=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    date=models.DateField(default=timezone.now)
    def __str__(self):
        return f"{agent.first_name} {agent.last_name}"
class Agent_total_income(models.Model):
    agent=models.ForeignKey(User,on_delete=models.CASCADE,null=True,related_name="income")
    amount=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    date=models.DateField(default=timezone.now)
class Payment_requested(models.Model):
    agent=models.ForeignKey(User,on_delete=models.CASCADE,null=True,related_name="withdraw")
    amount=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    method=models.ForeignKey(Bank_account,on_delete=models.CASCADE,null=True)
    status=models.CharField(max_length=100,default="Proccessing",null=True)
    date=models.DateField(default=timezone.now)
    acc_number=models.CharField(max_length=100,null=True)
    payed_at=models.DateTimeField(auto_now=True)
    holder=models.CharField(max_length=100,null=True)
    total=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    remain=models.DecimalField(max_digits=10,decimal_places=2,default=0)

  

class Not_method(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,null=True)
    email=models.BooleanField(default=True)
    sms=models.BooleanField(default=False)
    telegram=models.BooleanField(default=False)

class Regular_system_check(models.Model):
    period=models.IntegerField(null=True)
    link=models.SlugField(null=True)
    last_check=models.DateTimeField(auto_now=True)
    id_check=models.IntegerField(default=0)
class Subscription_plan(models.Model):
    TYP=(("1","Tenders plan"),("2","Jobs Plan"))
    amount=models.IntegerField(default=0)
    promoter_amount=models.IntegerField(default=0)
    sub_day=models.IntegerField(default=0)
    typ=models.CharField(max_length=100,choices=TYP,default=2)
    month=models.FloatField(null=True,default=0)
    #'amount','promoter_amount'
    def save(self,*args ,**kwargs):
        self.month=self.sub_day/30
        super().save(*args ,**kwargs)
    def __str__(self):
        if self.typ== "1":
            return f"subscription plan of tender for {self.month} months amount {self.amount} ETB"
        elif self.typ=="2":
            return f"subscription plan of job for {self.month} months amount {self.amount} ETB"



