from django import forms
from .models import *

from django.contrib.auth.models import User 
from django.contrib.auth.forms import PasswordChangeForm
class User_account(PasswordChangeForm):
   def __init__(self, *args, **kwargs):
    super().__init__(*args, **kwargs)
    for myField in self.fields:
        self.fields[myField].widget.attrs['style'] = "border:1px solid black ;border-radius:2px;flex-direction:column"
class Transfer_to_banck_form(forms.ModelForm):
   class Meta:
      model=Payment_through_bank
      fields=['image']

