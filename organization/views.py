from django.shortcuts import render,redirect
from base.forms import *
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from base.models import *
# Create your views here.
def company_register(request):
	user=User.objects.get(username=request.user)
	campany=Company.objects.get(user=user)		
	form=MyCompany_form()
	if request.method=="POST":
		form=MyCompany_form(request.POST,request.FILES)
		if form.is_valid():
			instance=form.save(commit=False)
			username=form.cleaned_data['email']
			typ=form.cleaned_data['lokingfor']
			password=form.cleaned_data['password']
			user=User.objects.get_or_create(username=username)
			usr=User.objects.get(username=username)
			usr.set_password(password)
			usr.typ=typ
			usr.save()
			instance.user=usr
			instance.save()
			messages.success(request,"company added successfully")
			cpm=Company.objects.get(user=usr)
			if cpm.aproved==False:
				return redirect("org:organization_home")
			else:
				return redirect("org:dashborad")
			
	return render(request,"job/conpany_register.html",{'form':form,"campany":campany})
def organization_home(request):
	user=User.objects.get(username=request.user)
	campany=Company.objects.get(user=user)
	if campany.aproved == True:
		return redirect('org:dashborad')
	return render(request,"org/organization_home.html",{"campany":campany})
def dashborad(request):
	user=User.objects.get(username=request.user)
	campany=Company.objects.get(user=user)
	return render(request,"org/dashboard.html",{"campany":campany})
def manage_jobs(request):
	job=Blog.objects.filter().order_by('posted_at')
	paginator=Paginator(job,10)
	page=request.GET.get('page')
	job_obj=paginator.get_page(page)
	return render(request,"org/manage_jobs.html",{"comp":job_obj})
def delete_job(request,id):
	bl=Blog.objects.get(id=id)
	if request.method=="POST":
		bl.delete()
		return redirect("org:manage_jobs")
	return render(request,"org/delete.html",{"obj":bl})


def post_job(request):
	form=Basic_job_form()
	if request.method=="POST":
		form=Basic_job_form(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request,"new Job has been posted successfully")
			return redirect('org:manage_jobs')
	return render(request,"org/post_job.html",{"form":form})
def update_job(request,id):
	bl=Blog.objects.get(id=id)
	form=Basic_job_form(instance=bl)
	if request.method=="POST":
		form=Basic_job_form(request.POST,instance=bl)
		if form.is_valid():
			form.save()
			messages.success(request,"new Job has been posted successfully")
			return redirect('org:manage_jobs')
	return render(request,"org/update_job.html",{"form":form})

	
def tender_post(request):
	bid=Chereta.objects.filter().order_by('-published_date')
	return render(request,"org/tender_post.html",{'bid':bid})
def manage_location(request):
	location=Location.objects.all().order_by('-title')
	return render(request,"org/manage_location.html",{'loc':location})
def register_location(request):
	form=Location_form()
	if request.method=="POST":
		form=Location_form(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request,"new location has been added successfully")
			return redirect('org:manage_location')
	return render(request,"org/register_location.html",{"form":form})
def manage_catagory(request):
	job_catagory=Catagories.objects.all()
	return render(request,"org/manage_catagory.html",{"cata":job_catagory})
def register_catagory(request):
	form=Catagories_form()
	if request.method=="POST":
		form=Catagories_form(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request,"new location has been added successfully")
			return redirect('org:manage_catagory')
	return render(request,"org/register_catagory.html",{"form":form})
def delete_job_catagory(request,id):
	cata=Catagories.objects.get(id=id)
	cata.delete()
	return redirect("org:manage_catagory")
def upload_job_image(request,id):
	blog=Blog.objects.get(id=id)
	form=Responsibilitie_form(instance=blog)
	if request.method=="POST":
		form=Responsibilitie_form(request.POST,instance=blog)
		if form.is_valid():
			form.save()
			
			messages.success(request,"new file uploaded successfully")
	image=blog.job.all()
		

	return render(request,"org/upload_job_image.html",{"form":form,"job":blog,"image":image})
def add_requirements(request,id):
	
	blog=Blog.objects.get(id=id)
	form=Requirements_form(instance=blog)
	if request.method=="POST":
		form=Requirements_form(request.POST,instance=blog)
		if form.is_valid():
			form.save()
			
			messages.success(request,"new file uploaded successfully")
	image=blog.job.all()
	return render(request,"org/add_requirements.html",{"form":form,"image":image})
def skill_to_have(request,id):
	
	blog=Blog.objects.get(id=id)
	form=SkillJob_form(instance=blog)
	if request.method=="POST":
		form=SkillJob_form(request.POST,instance=blog)
		if form.is_valid():
			form.save()
			
			messages.success(request,"new file uploaded successfully")
	image=blog.job.all()
	return render(request,"org/skill_to_have.html",{"form":form,"image":image})
def benefits_to_gain(request,id):
	blog=Blog.objects.get(id=id)
	form=Benefits_form(instance=blog)
	if request.method=="POST":
		form=Benefits_form(request.POST,instance=blog)
		if form.is_valid():
			form.save()
			messages.success(request,"new file uploaded successfully")
	image=blog.job.all()
	return render(request,"org/benefits_to_gain.html",{"form":form,"image":image})


def add_description_to_job(request,id):
	bl=Blog.objects.get(id=id)
	form=JobDescription_form(instance=bl)
	if request.method=="POST":
		form=JobDescription_form(request.POST,instance=bl)
		if form.is_valid():
			form.save()
	return render(request,"org/add_description_to_job.html",{'form':form})
def post_bid(request):
	user=User.objects.get(username=request.user)
	if request.method=="POST":
		form=Bid_form(request.POST)
		print("normal")
		if form.is_valid():
			print('valid')
			instance=form.save(commit=False)
			instance.created_by=user
			instance.save()
			messages.success(request,"new bid has been created successfully")
			return redirect('org:tender_post')

	form=Bid_form()
	return render(request,"org/post_bid.html",{"form":form})
def bid_catagory(request):
	cata=Bid_catagory.objects.all().order_by('title')

	return render(request,"org/bid_catagory.html",{'bid':cata})
def register_bid_catagory(request):
	if request.method=="POST":
		form=Bid_catagory_form(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request,"new bid has been created successfully")
			return redirect('org:bid_catagory')
	form=Bid_catagory_form()
	return render(request,"org/register_bid_catagory.html",{'form':form})
def manage_payements(request):
	payment=Chapa_Data.objects.all().order_by("-id")
	return render(request,"org/manage_payements.html",{"payment":payment})
def add_bid_description(request,id):
	chareta=Chereta.objects.get(id=id)
	form=Bid_description_form(instance=chareta)
	if request.method == "POST":
		form=Bid_description_form(request.POST,instance=chareta)
		if form.is_valid():
			form.save()
			messages.success(request,"description added successfully")
	return render(request,"org/add_bid_description.html",{"form":form})
def add_bid_requirements(request,id):
	chareta=Chereta.objects.get(id=id)
	form=Requirements_bid_form(instance=chareta)
	if request.method == "POST":
		form=Requirements_bid_form(request.POST,instance=chareta)
		if form.is_valid():
			form.save()
			messages.success(request,"description added successfully")
	return render(request,"org/add_bid_requirements.html",{"form":form})

def add_documents_tobid(request,id):
	chareta=Chereta.objects.get(id=id)

	form=Documents_form()
	if request.method=="POST":
		form=Documents_form(request.POST,request.FILES)
		if form.is_valid():
			instance=form.save(commit=False)
			instance.tender=chareta
			instance.save()
	doc=chareta.document.all()
	return render(request,"org/add_documents_tobid.html",{"form":form,"doc":doc})

