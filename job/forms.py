from django import forms
from .models import *
from users.models import *
from base.models import *
from organization.models import *
from django.contrib.auth.models import User 
from django.contrib.auth.forms import PasswordChangeForm
from django.forms import DateInput
class User_profileForm(forms.ModelForm):
    class Meta:
        model=User_profile
        fields=['fname','lname','phone','email','adreess','current_position','experience','education','availability']
class Education_form(forms.ModelForm):
    class Meta:
        model=Education
        fields=['level','school','cgpa','year_graduate']
        widgets = {
            'year_graduate': DateInput(attrs={'type': 'date'}),}
class Expriance_form(forms.ModelForm):
    class Meta:
        model=Expriance
        fields=['comp_name','job_title','start_date','end_date','detail']
        widgets = {
            'start_date': DateInput(attrs={'type': 'date'}),'end_date': DateInput(attrs={'type': 'date'})}
class Skill_form(forms.ModelForm):
    class Meta:
        model=Skill
        fields=['name','level']
class Project_form(forms.ModelForm):
    class Meta:
        model=Project
        fields=['title','description']
class Chapa_form(forms.ModelForm):
    class Meta:
        model=Chapa_Data
        fields="__all__"
class User_account(PasswordChangeForm):
   def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    for myField in self.fields:
        self.fields[myField].widget.attrs['class'] = 'form-control'
class Testimon_form(forms.ModelForm):
    class Meta:
        model=Testimon
        fields=['message']
class PaymentRequest_form(forms.ModelForm):
    class Meta:
        model=Payment_requested
        fields=['amount','method',"acc_number","holder"]
