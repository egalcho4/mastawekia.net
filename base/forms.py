from django import forms
from .models import *
from django.forms import DateInput
from organization.models import *
from users.models import *
class Confugrations_form(forms.ModelForm):
	class Meta:
		model=Configuration
		fields="__all__"
class PlanForm(forms.ModelForm):
	class Meta:
		model=Subscription_plan
		fields=['amount','promoter_amount']
class Requirements_bid_form(forms.ModelForm):
	class Meta:
		model=Chereta
		fields=['requirements']
class Documents_form(forms.ModelForm):
	class Meta:
		model=Documents
		fields=['file']
class Company_form(forms.ModelForm):
	class Meta:
		model=Company
		fields=['title','email','password','size','website','type','location','password','logo_image','description']
class MyCompany_form(forms.ModelForm):
	class Meta:
		model=Company
		fields=['title','email','password','size','website','location','password','description','contact_person','job_title','country','city','zipcode','state','founded','industry','lokingfor','phone']

		#widget={}
 #title,descr,text,user,posted_at,dedline,company,archived,state,catagory,min_expriance,position,max_expriance,location,locat,salary,typ
    #benefits,skill_to_have,requirements,responsibilitie
class Dapartiment_form(forms.ModelForm):
	class Meta:
		model=Departiment
		fields=['title','decription']


class Basic_job_form(forms.ModelForm):
	class Meta:
		model=Blog
		fields=['title','dedline','locat','departiment','salary','typ','min_expriance','max_expriance','level','company_name','premium_job','description_only','text','benefits','skill_to_have','requirements','responsibilitie']
		widgets = {
            'dedline': DateInput(attrs={'type': 'date'}),}
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.fields['locat'].widget = forms.CheckboxSelectMultiple()
		self.fields['locat'].queryset = Location.objects.all()
		self.fields['departiment'].widget = forms.CheckboxSelectMultiple()
		self.fields['departiment'].queryset = Departiment.objects.all()
		self.fields['level'].widget = forms.CheckboxSelectMultiple()
		self.fields['level'].queryset = Education_level.objects.all()
		
		

    
        
        
        
class JobDescription_form(forms.ModelForm):
	class Meta:
		model=Blog
		fields=['text']
class Benefits_form(forms.ModelForm):
	class Meta:
		model=Blog
		fields=['benefits']
class SkillJob_form(forms.ModelForm):
	class Meta:
		model=Blog
		fields=['skill_to_have']
class Requirements_form(forms.ModelForm):
	class Meta:
		model=Blog
		fields=['requirements']
class Responsibilitie_form(forms.ModelForm):
	class Meta:
		model=Blog
		fields=['responsibilitie']

class Location_form(forms.ModelForm):
	class Meta:
		model=Location
		fields="__all__"
class Departiment_form(forms.ModelForm):
	class Meta:
		model=Departiment
		fields="__all__"
class Catagories_form(forms.ModelForm):
	class Meta:
		model=Catagories
		fields=['name','description']
class Bid_form(forms.ModelForm):
	class Meta:
		model=Chereta
		fields=['title','categor','closing_date','loc','status','contact_person','contact_email','contact_phone','org','premium_bid','description']
		widgets = {
            'closing_date': DateInput(attrs={'type': 'date'}),}
        
        
        
	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.fields['categor'].widget = forms.CheckboxSelectMultiple()
		self.fields['categor'].queryset = Bid_catagory.objects.all()
    
class Bid_description_form(forms.ModelForm):
	class Meta:
		model=Chereta
		fields=['description']
class Bid_catagory_form(forms.ModelForm):
	class Meta:
		model=Bid_catagory
		fields="__all__"
class Upload_job_image_Form(forms.ModelForm):
	class Meta:
		model=Upload_FileJob
		fields=['image']


