from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.db.models import Q
from django.core.paginator import Paginator
from .forms import *
from .models import *
from django.contrib import messages
from users.models import *
from organization.forms import *
import os
def aprove_request(request,id):
	py=Payment_requested.objects.get(id=id)
	py.status="payed"
	py.save()
	return redirect("base:payment_request")

def payment_request(request):
	req=Payment_requested.objects.filter().order_by('-id')
	paginator=Paginator(req,100)
	page=request.GET.get('page')
	job_obj=paginator.get_page(page)
	return render(request,"base/payment_request.html",{'com':job_obj})
def aprove_trans(request,id):
	pay=Payment_through_bank.objects.get(id=id)
	try:
		
		user=User.objects.get(username=pay.user.username)
		chap=Chapa_Data.objects.get(user=user)
		chap.state="payed"
		chap.save()
		promoted_by=user.promoted_by
		promoter=""
		if promoted_by:
		       promoter=User.objects.get(uid=promoted_by)
		if user.promoted_by!="0":
			if user.promo_given == "not":
				if chap.typ == 2:
					sub=Subscription_plan.objects.get(amount=chap.amount,typ=1)
					agent=Agent_gain(agent=promoter,user=user,amount=sub.promoter_amount)
					agent.save()
					gnbypromo=GainByPromotion.objects.get_or_create(user=promoter)
					agent_tot=Agent_total_income.objects.get_or_create(agent=promoter)
					gnbypr=GainByPromotion.objects.get(user=promoter)
					gnbypr.amount+=sub.promoter_amount
					gnbypr.save()
					
					total=Agent_total_income.objects.get(agent=promoter)

					total.amount+=sub.promoter_amount
					total.save()
					user.promo_given="Yes"
					user.save()
					ch=Chapa_Data.objects.get(id=pay.chapa.id)
					ch.state="payed"
					ch.save()


				else:
					sub=Subscription_plan.objects.get(amount=chap.amount,typ=2)
					agent=Agent_gain(agent=promoter,user=user,amount=sub.promoter_amount)
					agent.save()
					agent_tot=Agent_total_income.objects.get_or_create(agent=promoter)
					total=Agent_total_income.objects.get(agent=promoter)
					gnbypromo=GainByPromotion.objects.get_or_create(user=promoter)
					agent_tot=Agent_total_income.objects.get_or_create(agent=promoter)
					gnbypr=GainByPromotion.objects.get(user=promoter)
					gnbypr.amount+=sub.promoter_amount
					gnbypr.save()
					total.amount+=sub.promoter_amount
					total.save()
					user.promo_given="Yes"
					user.save()
					ch=Chapa_Data.objects.get(id=pay.chapa.id)
					ch.state="payed"
					ch.save()
			else:
				pass
	except:
		ch=Chapa_Data.objects.get(id=pay.chapa.id)
		ch.state="payed"
		ch.save()
		
	return redirect('base:aprove_tarnsfered_payements')
def aprove_tarnsfered_payements(request):
	bank=Payment_through_bank.objects.filter().order_by('-date')
	return render(request,"base/aprove_tarnsfered_payements.html",{"bank":bank})
def configurations(request):
	config=Configuration.objects.get(id=1)
	form=Confugrations_form(instance=config)
	if request.method=="POST":
		form=Confugrations_form(request.POST,instance=config)
		if form.is_valid():
			form.save()
	return render(request,"base/configurations.html",{"config":config,"form":form})
@login_required
def bid_upload_images(request,id):
    if request.method == 'POST':
        files = request.FILES.getlist('files')
        results = []
        
        for file in files:
            try:
                # Save to database
                uploaded = UploadedFile.objects.create(
                    user=request.user,
                    file=file,
                    original_name=file.name,
                    file_size=file.size,
                    content_type=file.content_type
                )
                results.append({
                    'id': uploaded.id,
                    'name': uploaded.original_name,
                    'size': uploaded.file_size,
                    'url': uploaded.file.url,
                    'type': uploaded.content_type
                })
            except Exception as e:
                results.append({
                    'name': file.name,
                    'error': str(e)
                })
        
        return JsonResponse({'files': results})
    
    return render(request, 'base/bid_upload_images.html')

@login_required
def get_files(request):
    files = UploadedFile.objects.filter(user=request.user).order_by('-uploaded_at')
    file_data = [{
        'id': f.id,
        'name': f.original_name,
        'size': f.file_size,
        'url': f.file.url,
        'type': f.content_type,
        'uploaded_at': f.uploaded_at.strftime('%Y-%m-%d %H:%M')
    } for f in files]
    return JsonResponse({'files': file_data})
    


def deactivate_user(request,id):
	user=User.objects.get(id=id)
	user.is_active=False
	user.save()
	return redirect('base:user_management')
def activate_user(request,id):
	user=User.objects.get(id=id)
	user.is_active=True
	user.save()
	return redirect('base:user_management')
def is_ajax(request):
    return request.META.get('HTTP_X_REQUESTED_WITH') == 'XMLHttpRequest'
# Create your views here.
def departiment_register(request):
	depa=Departiment.objects.all()
	query=request.GET.get('q',False)
	if query:
		depa=Departiment.objects.filter(title__icontains=query)
	return render(request,"base/departiment.html",{"depa":depa})
from django.db.models import Q
def agent_management(request):
	agent=Agent_gain.objects.filter().order_by('-id')
	query=request.GET.get('query')
	typ=request.GET.get('typ')
	if query:
		agent = Agent_gain.objects.filter(
    Q(user__first_name__icontains=query) |
    Q(user__last_name__icontains=query) |
    Q(user__username__icontains=query)
).order_by('-id')
	if typ:
		agent = Agent_gain.objects.filter(
    Q(user__typ__icontains=typ)
).order_by('-id')

	paginator=Paginator(agent,100)
	page=request.GET.get('page')
	page_obj=paginator.get_page(page)

	return render(request,"base/agent_management.html",{"page_obj":page_obj})
def delete_departiment(request,id):
	dep=Departiment.objects.get(id=id)
	dep.delete()
	return redirect('base:departiment_register')
def reg_depa(request):
	form=Dapartiment_form()
	if request.method =="POST":
		form=Dapartiment_form(request.POST)
		if form.is_valid():
			form.save()
			return redirect("base:departiment_register")
	return render(request,"base/reg_depa.html",{"form":form})
def dashboard(request):
	job=Blog.objects.filter().count()
	bid=Chereta.objects.filter().count()
	user=User.objects.filter().count()
	context={
	"job":job,
	"bid":bid,
	"user":user,
	}
	
	return render(request,"base/dashboard.html",context)
def delete_bid_catagory(request,id):
	cata=Bid_catagory.objects.get(id=id)
	cata.delete()
	return redirect("base:bid_catagory")
def login_user(request):
	if request.method=="POST":
		email=request.POST.get('email',False)
		password=request.POST.get('password',False)
		user=authenticate(username=email,password=password)
		if user is not None:
			login(request,user)
			if request.user.typ == 0:
				return redirect("base:dashboard")
			elif request.user.typ == 1:
				return redirect("tender:tender_home")
			elif request.user.typ == 2:
				return redirect("job:job_home")
			elif request.user.typ == 3 or request.user.typ == 4:
				comp=User.objects.get(username=request.user)
				cmpm=comp.comp.all()
				for company in cmpm:
					if company.aproved == True:
						return redirect("org:dashborad")
					else:
						return redirect("org:organization_home")


			
		return JsonResponse({"status":"error","message":"failed to login"})
			


	return render(request,"base/login.html")
def manage_jobs(request):
	job=Blog.objects.filter().order_by('-posted_at')
	query=request.GET.get('q',False)
	catagory=request.GET.get('ct',False)
	if query:
		job=Blog.objects.filter(title__icontains=query)
	if catagory:
		job=Blog.objects.filter(catagory__name__icontains=catagory)
	paginator=Paginator(job,100)
	page=request.GET.get('page')
	job_obj=paginator.get_page(page)
	cat=Catagories.objects.filter()
	return render(request,"base/manage_jobs.html",{"comp":job_obj,"cata":cat})
def delete_job(request,id):
	bl=Blog.objects.get(id=id)
	if request.method=="POST":
		bl.delete()
		return redirect("base:manage_jobs")
	return render(request,"base/delete.html",{"obj":bl})
def delete_location(request,id):
	loc=Location.objects.get(id=id)
	loc.delete()
	return redirect("base:manage_location")


def post_job(request):
	form=Basic_job_form()
	if request.method=="POST":
		form=Basic_job_form(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request,"new Job has been posted successfully")
			return redirect('base:manage_jobs')
	return render(request,"base/post_job.html",{"form":form})
def update_job(request,id):
	bl=Blog.objects.get(id=id)
	form=Basic_job_form(instance=bl)
	if request.method=="POST":
		form=Basic_job_form(request.POST,instance=bl)
		if form.is_valid():
			form.save()
			messages.success(request,"new Job has been posted successfully")
			return redirect('base:manage_jobs')
	return render(request,"base/update_job.html",{"form":form})

	
def tender_post(request):
	bid=Chereta.objects.filter().order_by('-published_date')
	query=request.GET.get('q',False)
	if query:
		bid=Chereta.objects.filter(title__icontains=query)
	return render(request,"base/tender_post.html",{'bid':bid})
def user_management(request):
	user=User.objects.filter().order_by('first_name','last_name')
	query=request.GET.get('q',False)
	email=request.GET.get('e',False)
	name=request.GET.get('n',False)
	if query:
		user=User.objects.filter(username__icontains=query)
	if email:
		user=User.objects.filter(email__icontains=email)
	if name:
		user=User.objects.filter(Q(first_name__icontains=name)|Q(last_name__icontains=name))
	return render(request,"base/user_management.html",{'user':user})
def manage_conpany(request):
	compan=Company.objects.filter().order_by('title')
	query=request.GET.get('q',False)
	if query:
		compan=Company.objects.filter(title__icontains=query)
	paginator=Paginator(compan,100)
	page=request.GET.get('page')
	company=paginator.get_page(page)
	return render(request,"base/manage_conpany.html",{'comp':company})
def aprove_campany(request,id):
	cm=Company.objects.get(id=id)
	cm.aproved=True
	cm.save()
	return redirect('base:manage_conpany')

def delete_company(request,id):
	comp=Company.objects.get(id=id)
	comp.delete()
	messages.success(request,"company added successfully")
	return redirect("base:manage_conpany")

def register_new_company(request):
	form=Company_form()
	if request.method=="POST":

		form=Company_form(request.POST,request.FILES)
		if form.is_valid():
			
			instance=form.save(commit=False)
			image=form.cleaned_data['logo_image']
			username=form.cleaned_data['email']
			password=form.cleaned_data['password']
			user=User.objects.get_or_create(username=username)
			usr=User.objects.get(username=username)
			usr.set_password(password)
			usr.save()
			instance.user=usr
			instance.aproved=True
			instance.save()
			messages.success(request,"company added successfully")
			return redirect("base:manage_conpany")

	return render(request,"base/register_new_company.html",{"form":form})
def update_company(request,id):
	comp=Company.objects.get(id=id)
	form=Company_form(instance=comp)
	if request.method=="POST":

		form=Company_form(request.POST,request.FILES,instance=comp)
		print("posted")
		if form.is_valid():
			
			instance=form.save(commit=False)
			image=form.cleaned_data['logo_image']
			username=form.cleaned_data['email']
			password=form.cleaned_data['password']
			user=User.objects.get_or_create(username=username)
			usr=User.objects.get(username=username)
			usr.set_password(password)
			usr.save()
			instance.user=usr
			instance.save()
			messages.success(request,"company added successfully")
			return redirect("base:manage_conpany")
	return render(request,"base/update_company.html",{'form':form})
def manage_location(request):
	location=Location.objects.all().order_by('-title')
	return render(request,"base/manage_location.html",{'loc':location})
def register_location(request):
	form=Location_form()
	if request.method=="POST":
		form=Location_form(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request,"new location has been added successfully")
			return redirect('base:manage_location')
	return render(request,"base/register_location.html",{"form":form})
def manage_catagory(request):
	job_catagory=Catagories.objects.all()
	query=request.GET.get('q',False)
	if query:
		job_catagory=Catagories.objects.filter(name__icontains=query)
	return render(request,"base/manage_catagory.html",{"cata":job_catagory})
def register_catagory(request):
	form=Catagories_form()
	if request.method=="POST":
		form=Catagories_form(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request,"new location has been added successfully")
			return redirect('base:manage_catagory')
	return render(request,"base/register_catagory.html",{"form":form})
def delete_job_catagory(request,id):
	cata=Catagories.objects.get(id=id)
	cata.delete()
	return redirect("base:manage_catagory")
def upload_job_image(request,id):
	blog=Blog.objects.get(id=id)
	form=Responsibilitie_form(instance=blog)
	if request.method=="POST":
		form=Responsibilitie_form(request.POST,instance=blog)
		if form.is_valid():
			form.save()
			
			messages.success(request,"new file uploaded successfully")
	image=blog.job.all()
		

	return render(request,"base/upload_job_image.html",{"form":form,"job":blog,"image":image})
def add_requirements(request,id):
	
	blog=Blog.objects.get(id=id)
	form=Requirements_form(instance=blog)
	if request.method=="POST":
		form=Requirements_form(request.POST,instance=blog)
		if form.is_valid():
			form.save()
			
			messages.success(request,"new file uploaded successfully")
	image=blog.job.all()
	return render(request,"base/add_requirements.html",{"form":form,"image":image})
def skill_to_have(request,id):
	
	blog=Blog.objects.get(id=id)
	form=SkillJob_form(instance=blog)
	if request.method=="POST":
		form=SkillJob_form(request.POST,instance=blog)
		if form.is_valid():
			form.save()
			
			messages.success(request,"new file uploaded successfully")
	image=blog.job.all()
	return render(request,"base/skill_to_have.html",{"form":form,"image":image})
def benefits_to_gain(request,id):
	blog=Blog.objects.get(id=id)
	form=Benefits_form(instance=blog)
	if request.method=="POST":
		form=Benefits_form(request.POST,instance=blog)
		if form.is_valid():
			form.save()
			messages.success(request,"new file uploaded successfully")
	image=blog.job.all()
	return render(request,"base/benefits_to_gain.html",{"form":form,"image":image})


def add_description_to_job(request,id):
	bl=Blog.objects.get(id=id)
	form=JobDescription_form(instance=bl)
	if request.method=="POST":
		form=JobDescription_form(request.POST,instance=bl)
		if form.is_valid():
			form.save()
	return render(request,"base/add_description_to_job.html",{'form':form})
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
			return redirect('base:tender_post')

	form=Bid_form()
	return render(request,"base/post_bid.html",{"form":form})
def bid_catagory(request):
	cata=Bid_catagory.objects.all().order_by('title')
	query=request.GET.get('query',False)
	if query:
		cata=Bid_catagory.objects.filter(title__icontains=query)

	return render(request,"base/bid_catagory.html",{'bid':cata})
def edit_bid(request,id):
	chereta=Chereta.objects.get(id=id)
	form =Bid_form(instance=chereta)
	if request.method=="POST":
		form=Bid_form(request.POST,instance=chereta)
		if form.is_valid():
			form.save()
	return render(request,"base/post_bid.html",{"form":form})
def delete_bid(request,id):
	ch=Chereta.objects.get(id=id)
	ch.delete()
	return redirect('base:tender_post')

def register_bid_catagory(request):
	if request.method=="POST":
		form=Bid_catagory_form(request.POST)
		if form.is_valid():
			form.save()
			messages.success(request,"new bid has been created successfully")
			return redirect('base:bid_catagory')
	form=Bid_catagory_form()
	return render(request,"base/register_bid_catagory.html",{'form':form})
def manage_payements(request):
	payment=Chapa_Data.objects.all().order_by("-id")
	return render(request,"base/manage_payements.html",{"payment":payment})

def approve_payment(request,id):
	payment=Chapa_Data.objects.get(id=id)
	payment.state="payed"
	payment.save()
	return redirect("base:manage_payements")

def add_bid_description(request,id):
	chareta=Chereta.objects.get(id=id)
	form=Bid_description_form(instance=chareta)
	if request.method == "POST":
		form=Bid_description_form(request.POST,instance=chareta)
		if form.is_valid():
			form.save()
			messages.success(request,"description added successfully")
	return render(request,"base/add_bid_description.html",{"form":form})
def add_bid_requirements(request,id):
	chareta=Chereta.objects.get(id=id)
	form=Requirements_bid_form(instance=chareta)
	if request.method == "POST":
		form=Requirements_bid_form(request.POST,instance=chareta)
		if form.is_valid():
			form.save()
			messages.success(request,"description added successfully")
	return render(request,"base/add_bid_requirements.html",{"form":form})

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
	return render(request,"base/add_documents_tobid.html",{"form":form,"doc":doc})
def subscription_plan(request):
	sub=Subscription_plan.objects.all()
	return render(request,"base/subscription_plan.html",{"plan":sub})
def update_subplan(request,id):
	sub=Subscription_plan.objects.get(id=id)
	form=PlanForm(instance=sub)
	if request.method =="POST":
		form=PlanForm(request.POST,instance=sub)
		if form.is_valid():
			form.save()
	return render(request,"base/update_subplan.html",{'form':form})
def undo_payments(request,id):
	chapa=Chapa_Data.objects.get(id=id)
	chapa.state="CREATED"
	chapa.save()
	return redirect("base:manage_payements")
def contact_us(request):
	contact=Contact.objects.filter().order_by('-date')
	paginator=Paginator(contact,25)
	page=request.GET.get('page')
	page_obj=paginator.get_page(page)
	return render(request,"base/contact_us.html",{"page_obj":page_obj})
		