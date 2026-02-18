from django import forms
from .models import *
from base.models import *

class ImageUploadForm(forms.Form):
    pass
class Subscribe_job_form(forms.ModelForm):
    class Meta:
        model=Subscribe
        fields=['location','departiment','education']
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['location'].widget = forms.CheckboxSelectMultiple()
        self.fields['location'].queryset = Location.objects.all()
        self.fields['departiment'].widget = forms.CheckboxSelectMultiple()
        self.fields['departiment'].queryset = Departiment.objects.all()
        self.fields['education'].widget = forms.CheckboxSelectMultiple()
        self.fields['education'].queryset = Education_level.objects.all()
class Subscribe_bid_form(forms.ModelForm):
    class Meta:
        model=Subscribe
        fields=['catagories','location']
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['location'].widget = forms.CheckboxSelectMultiple()
        self.fields['location'].queryset = Location.objects.all()
        self.fields['catagories'].widget = forms.CheckboxSelectMultiple()
        self.fields['catagories'].queryset = Bid_catagory.objects.all()