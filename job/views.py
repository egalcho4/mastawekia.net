from django.shortcuts import render,redirect
from base.models import *
# Create your views here.
from django.db.models import Q,Sum
from django.core.paginator import Paginator
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
import uuid
from organization.models import *
from .utils import send_welcome_email
from django.core.mail import send_mail
from users.models import *
import uuid
from datetime import timedelta,datetime,date
from django.http import JsonResponse
import requests
from .sendemail import *
from .forms import *
from users.forms import *
from organization.forms import *
from django.views.decorators.csrf import csrf_exempt
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.utils import timezone
from datetime import timedelta
def saved_job(request,id):
	job=Blog.objects.get(id=id)
	user=User.objects.get(username=request.user)
	saved=Saved_jobs(user=user,job=job,title=job.title)
	saved.save()
	return redirect("job:jobsDetails",id)
def home(request):
	bl=Blog.objects.filter().order_by('-posted_at')[:3]
	query=request.GET.get('q',False)
	catagory=request.GET.get('catagory',False)
	location=request.GET.get('l',False)
	try:
		if request.user.is_authenticated:
			usd=User.objects.get(Q(email=request.user.email)|Q(username=request.user))
			if usd.typ == None:
				return redirect("users:afterlogin")

	except:
		pass
	if query:
		bl=Blog.objects.filter(title__icontains=query).order_by('-posted_at')[:3]
	if catagory:
		bl=Blog.objects.filter(catagory__name__icontains=catagory).order_by('-posted_at')[:3]
	if query and catagory:
		bl=Blog.objects.filter(Q(title_icontains=query)|Q(catagory__name__icontains=catagory)).order_by('-posted_at')[:3]
	if location:
		bl=Blog.objects.filter(locat__title__icontains=location).order_by('-posted_at')[:3]
	chereta=Chereta.objects.filter().order_by('-published_date')[:3]
	bid_q=request.GET.get('bq',False)
	cat=request.GET.get('cat',False)
	if bid_q:
		chereta=Chereta.objects.filter(title__icontains=bid_q).order_by('-published_date')[:3]
	if cat:
		chereta=Chereta.objects.filter(categor__title__icontains=cat).order_by('-published_date')[:3]
	cat=Catagories.objects.all().order_by('name')
	paginator = Paginator(bl, 5)
	page_number = request.GET.get('page')
	page_obj = paginator.get_page(page_number)
	comp=Company.objects.all()
	bid_cat=Bid_catagory.objects.all()
	
	subj2=Subscription_plan.objects.get(month=6,typ="2")
	subj3=Subscription_plan.objects.get(month=12,typ="2")
	
	subb2=Subscription_plan.objects.get(month=6,typ="1")
	subb3=Subscription_plan.objects.get(month=12,typ="1")
	
	chapa=False
	chap=False
	if request.user.is_authenticated:
		user=User.objects.get(username=request.user)
		chapad=Chapa_Data.objects.filter(user=user,typ=2,state="payed")
		chapd=Chapa_Data.objects.filter(user=user,typ=1,state="payed")
		chapa=chapad if chapad else False
		chap=chapd if chapd else False
		

	
	
	
	loc=Location.objects.all()
	testmon=Testimon.objects.filter().order_by('-date')[:3]
	context={
	"bidc":bid_cat,"job":bl,'cat':cat,'comp':comp,'chereta':chereta,
	"subj2":subj2,"subj3":subj3,"subb2":subb2,
	"subb3":subb3,
	"chapa":chapa,
	"chap":chap,
	"loc":loc,
	"mon":testmon
	}
	return render(request,"job/home.html",context)
def job_home(request):

	bl=Blog.objects.filter().order_by('-posted_at')
	query=request.GET.get('q',False)
	catagory=request.GET.get('catagory',False)
	location=request.GET.get('l',False)
	exp=request.GET.get('exp',False)
	min_salary=request.GET.get('mins',False)
	max_salery=request.GET.get('maxs',False)
	selected_typ = request.GET.getlist('typ')
	cony=request.GET.get('company',False)
	subj3=Subscription_plan.objects.get(month=12,typ="2")
	
	chapa=""
	if request.user.is_authenticated:
		user=User.objects.get(username=request.user)
		chapad=Chapa_Data.objects.filter(user=user,typ="1",state="payed")
		chapa=chapad if chapad else ""

		
	if min_salary and max_salery:
		bl=Blog.objects.filter(salary__gte=min_salary, salary__lte=max_salery).order_by('-posted_at')[:3]


	if query:
		bl=Blog.objects.filter(title__icontains=query).order_by('-posted_at')[:3]
	if catagory:
		bl=Blog.objects.filter(catagory__name__icontains=catagory).order_by('-posted_at')[:3]
	if query and catagory:
		bl=Blog.objects.filter(Q(title_icontains=query)|Q(catagory__name__icontains=catagory)).order_by('-posted_at')[:3]
	if location:
		bl=Blog.objects.filter(locat__title__icontains=location).order_by('-posted_at')[:3]




	cat=Departiment.objects.all().order_by('title')
	paginator = Paginator(bl, 5)
	page_number = request.GET.get('page')
	page_obj = paginator.get_page(page_number)
	comp=Company.objects.all().order_by('title')
	loca=Location.objects.all().order_by('title')
	
	return render(request,"job/job_home.html",{"job":page_obj,'chapa':chapa,"loc":loca,'cata':cat,"comp":comp,"subj3":subj3})
def jobsDetails(request,id):
	chapa=False
	if request.user.is_authenticated:
		user=User.objects.get(username=request.user)
		chapad=Chapa_Data.objects.filter(user=user,typ=1,state="payed")
		chapa=chapad if chapad else False
	
	bl=Blog.objects.get(id=id)
	similar=Blog.objects.filter(catagory=bl.catagory)
	return render(request,"job/jobDetails.html",{"job":bl,"similar":similar,"chapa":chapa})
def login_user(request):
	if request.method=="POST":
		email=request.POST.get('email',False)
		password=request.POST.get('password',False)
		user=authenticate(username=email,password=password)
		if user is not None:
			login(request,user)
			if request.user.typ == 0 :
				return redirect("base:dashboard")
			elif request.user.typ == 1 :
				return redirect("tender:tender_home")
			elif request.user.typ == 2 :
				return redirect("job:job_home")
			elif request.user.typ == 3 or request.user.typ == 4:
				comp=User.objects.get(username=request.user)
				cmpm=comp.comp.all()
				for company in cmpm:
					if company.aproved == True:
						return redirect("org:dashborad")
					else:
						return redirect("org:organization_home")

			
		messages.success(request,"No active account with given creadentials ")
	return render(request,"job/login.html")
def register(request):
	try:
		if request.method=="POST":
			typ=request.POST.get("type",False)
			fname=request.POST.get("fname",False)
			lname=request.POST.get("lname",False)
			phone=request.POST.get("phone",False)
			email=request.POST.get("email",False)
			password=request.POST.get("password",False)
			password1=request.POST.get("password1",False)
			plan=request.POST.get("plan",False)
			promo=request.POST.get("promo",False)
			uid=uuid.uuid4().hex[0:8]
			if int(typ)==1:
				user=User.objects.get_or_create(email=email,username=phone)
				usr=User.objects.get(email=email,username=phone)
				if password==password1:
					usr.username=phone
					usr.first_name=fname
					usr.last_name=lname
					usr.uid=uid
					usr.set_password(password)
					usr.typ=typ
					usr.save()
					if promo:
						usr.promoted_by=promo
						usr.save()
						promouser=User.objects.get(uid=promo)
						promotion=Promotion(promoter=promouser,promoted=usr)
						promotion.save()
					profile=User_profile(fname=fname,user=usr,lname=lname,email=email,phone=phone)
					profile.save()
					chapa=Chapa_Data.objects.get_or_create(user=usr)
					
					
					messages.success(request,"account created successfully")
					return redirect("job:login_user")
				else:
					messages.error(request,"password is not match")

				
			elif int(typ)==2:
				profetion=request.POST.get("title",False)
				industry=request.POST.get("industry",False)
				user_skill=request.POST.get("user_skill",False)
				#filed=request.FILES["filed"]
				user=User.objects.get_or_create(email=email,username=phone)
				usr=User.objects.get(email=email,username=phone)
				
				u_skill=[]
				if user_skill:
					usr_skill=user_skill.split(",")
				
				if password==password1:
					usr.username=phone
					usr.first_name=fname
					usr.last_name=lname
					usr.profetion=profetion
					usr.typ=typ

					usr.industry=industry
					usr.uid=uid
					usr.set_password(password)
					usr.save()
					if promo:
						usr.promoted_by=promo
						usr.save()
						promouser=User.objects.get(uid=promo)
						promotion=Promotion(promoter=promouser,promoted=usr)
						promotion.save()
					profile=User_profile(fname=fname,user=usr,lname=lname,email=email,phone=phone)
					profile.save()
					chapa=Chapa_Data.objects.get_or_create(user=usr)
					
					
				
					if user_skill:
						
						for skill in u_skill:
							usr_skill=User_skill(skill=skill,user=usr)
							usr_skill.save()
					if promo:
						promoted_user=User.objects.get(uid=promo)
						pro=Promotion(promoter=promoted_user,promoted=usr,typ=typ)
						pro.save()

						messages.success(request,"account created successfully")
						return redirect("job:login_user")
					messages.success(request,"account created successfully")
					return redirect("job:login_user")
				else:
					messages.error(request,"password is not match")
	except:
		messages.error(request,"same thing want wrong")

		    
		    
				

					





	return render(request,"job/register.html")
def register_sub(request,id):
	try:
		request.session["sub"]=id
		if request.method=="POST":
			typ=request.POST.get("type",False)
			fname=request.POST.get("fname",False)
			lname=request.POST.get("lname",False)
			phone=request.POST.get("phone",False)
			email=request.POST.get("email",False)
			password=request.POST.get("password",False)
			password1=request.POST.get("password1",False)
			plan=request.POST.get("plan",False)
			promo=request.POST.get("promo",False)
			uid=uuid.uuid4().hex[0:8]
			if int(typ)==1:
				user=User.objects.get_or_create(email=email,username=phone)
				usr=User.objects.get(email=email,username=phone)
				if password==password1:
					usr.username=phone
					usr.first_name=fname
					usr.last_name=lname
					usr.uid=uid
					usr.set_password(password)
					usr.typ=typ
					usr.save()
					if promo:
						promouser=User.objects.get(uid=promo)
						promotion=Promotion(promoter=promouser,promoted=usr)
						promotion.save()
					chapa=Chapa_Data.objects.get_or_create(user=usr)
					
					spln=Subscription_plan.objects.get(amount=id,typ=str(typ))
					sub_day=spln.sub_day
					sm=int(sub_day)
					today=datetime.now()
					end_date=today+timedelta(days=sm)
					ref_id=uuid.uuid4()
					amount=id
					chap=Chapa_Data.objects.ge(user=usr)
					#chap.id=ref_id
					chap.amount=amount
					chap.sub_day=sm
					chap.end_date=end_date
					chap.sub_m=spln.month
					chap.month=spln.month
					chap.typ=typ
					chap.save()
					messages.success(request,"account created successfully")
					return redirect("users:proccessing_payments")
				
					
				else:
					messages.error(request,"password is not match")

				
			elif int(typ)==2:
				profetion=request.POST.get("title",False)
				industry=request.POST.get("industry",False)
				user_skill=request.POST.get("user_skill",False)
				#filed=request.FILES["filed"]
				user=User.objects.get_or_create(email=email,username=phone)
				usr=User.objects.get(email=email,username=phone)
				
				u_skill=[]
				if user_skill:
					usr_skill=user_skill.split(",")
				
				if password==password1:
					usr.username=phone
					usr.first_name=fname
					usr.last_name=lname
					usr.profetion=profetion
					usr.typ=typ

					usr.industry=industry
					usr.uid=uid
					usr.set_password(password)
					usr.save()
					if user_skill:
						for skill in u_skill:
							usr_skill=User_skill(skill=skill,user=usr)
							usr_skill.save()
					if promo:
						promouser=User.objects.get(uid=promo)
						promotion=Promotion(promoter=promouser,promoted=usr)
						promotion.save()
					chapa=Chapa_Data(user=usr)
					chapa.save()
					spln=Subscription_plan.objects.get(amount=id,typ=str(typ))
					sub_day=spln.sub_day
					sm=int(sub_day)
					today=datetime.now()
					end_date=today+timedelta(days=sm)
					ref_id=uuid.uuid4()
					amount=id
					chap=Chapa_Data.objects.ge(user=usr)
					chap.id=ref_id
					chap.amount=amount
					chap.sub_day=sm
					chap.end_date=end_date
					chap.sub_m=spln.month
					chap.month=spln.month
					chap.typ=typ
					chap.save()
					messages.success(request,"account created successfully")
					return redirect("users:proccessing_payments")
					
					
				else:
					messages.error(request,"password is not match")
	except:
		messages.error(request,"same thing want wrong")


			    
		    
				

					





	return render(request,"job/register_sub.html")
@login_required
@csrf_exempt
def initiate_payment(request):
    if request.method == "POST":
    	
        
        amount = request.POST.get("amount")
        uid=uuid.uuid4().hex[:12]
        email = request.user.email
        token="CHASECK_TEST-kMP8QtPaQ40NS7nnWk4fN9dUet6iyGqp"

        # Chapa API endpoint
        url = "https://api.chapa.co/v1/transaction/initialize"

        # Headers and payload
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }
        payload = {
            "amount": amount,
            "currency": "ETB",
            "email": email,
            "callback_url": "localhost:8000/success_url/",
            "first_name": "John",
            "last_name": "Doe",
            "phone_number":request.user.phone,
            "tx_ref":uid
        }

        # Make the request
        response = requests.post(url, json=payload, headers=headers)
        data = response.json()
        print(data)

        # Redirect user to Chapa payment page
        if response.status_code == 200:
        	print("200")
        	return JsonResponse({"url": data['data']['checkout_url']})
        	
            
        else:
            return JsonResponse({"error": "Failed to initiate payment"})

    return JsonResponse({"error": "Invalid request"}, status=400)
@login_required
def success_url(request):
	try:
		user=User.objects.get(username=request.user)
		chap=Chapa_Data.objects.get(user=user)
		chap.state="payed"
		chap.save()
		promoted_by=user.promoted_by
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
			else:
				pass
		else:
			pass
		
		
		if chap.typ==1:
			return redirect("job:job_home")

		elif chap.typ==2:
			return redirect("tender:tender_home")
		else:
			return redirect("job:home")
	except:
		return redirect("job:home")
def request_payement(request):
	try:
		user=User.objects.get(username=request.user)
		gnby=GainByPromotion.objects.get(user=user)
		if request.method=="POST":
			form=PaymentRequest_form(request.POST)
			if form.is_valid():
				instance=form.save(commit=False)
				amount=form.cleaned_data['amount']
				print(amount)

				if amount>gnby.amount:
					notf=Notification(user=user,title="Request Failed You Have insufisuent balance ")
					notf.save()
					if user.typ==1:
						return redirect("tender:profile")
					else:
						return redirect("job:profile")
				     
				else:
					#remain=gnby.amount-amount

					instance.agent=user
					#instance.total=gnby.amount
					#instance.remain=remain
					instance.save()
					notf=Notification(user=user,title="You placed withdraw order successfully")
					notf.save()

					if user.typ==1:
						return redirect("tender:profile")
					else:
						return redirect("job:profile")
	except:
	      return redirect("job:home")
@login_required
def subscribe_job(request):
	user=User.objects.get(username=request.user)
	sub1=Subscribe.objects.get_or_create(user=user)
	sub=Subscribe.objects.get(user=user)
	
	if request.method=="POST":
		form=Subscribe_job_form(request.POST,instance=sub)
		if form.is_valid():
			form.sav()
			return redirect("job:profile")
	return redirect("job:profile")




			
def profile(request):
	educationForm=Education_form()
	exprianceform=Expriance_form()
	user=User.objects.get(username=request.user)
	notf=Notification.objects.filter(user=user).order_by('-id')
	chap=Chapa_Data.objects.filter(user=user,typ=1)
	education=Education.objects.filter(user=user)
	expriance=Expriance.objects.filter(user=user)
	requestForm=PaymentRequest_form()
	profile=""
	uspf=User_profile.objects.get_or_create(user=user)
	profile=User_profile.objects.get(user=user)
	profileForm=User_profileForm(instance=profile)
	promotion=Promotion.objects.filter(promoter=user)
	
	days = int(request.GET.get('days', 30))
	today = date.today()
	start_date = today - timedelta(days=days)
	dayw=int(request.GET.get('days',7))
	start_week=today-timedelta(days=dayw)
	daytoday=int(request.GET.get('days',1))
	day_start=today-timedelta(days=daytoday-1)
	total_promo=Promotion.objects.filter(promoter=user,date__range=[start_date,today]).count()
	total_promow=Promotion.objects.filter(promoter=user,date__range=[start_week,today]).count()
	total_promod=Promotion.objects.filter(promoter=user,date__range=[day_start,today]).count()
    
	total_gain=Agent_total_income.objects.filter(agent=user,date__range=[start_date,today]).aggregate(amount=Sum("amount"))["amount"]
	withdraw=Payment_requested.objects.filter(agent=user,date__range=[start_date,today]).aggregate(amount=Sum("amount"))["amount"]
	wthd=withdraw if withdraw else 0
	totald=total_gain if total_gain else 0
	remain=int(totald)-int(wthd)
	total_gainw=Agent_total_income.objects.filter(agent=user,date__range=[start_week,today]).aggregate(amount=Sum("amount"))["amount"]
	withdraww=Payment_requested.objects.filter(agent=user,date__range=[start_week,today]).aggregate(amount=Sum("amount"))["amount"]
	wthdw=withdraww if withdraww else 0
	totaldw=total_gainw if total_gainw else 0
	remainw=int(totaldw)-int(wthdw)
	total_gaind=Agent_total_income.objects.filter(agent=user,date__range=[day_start,today]).aggregate(amount=Sum("amount"))["amount"]
	withdrawd=Payment_requested.objects.filter(agent=user,date__range=[day_start,today]).aggregate(amount=Sum("amount"))["amount"]
	wthdd=withdrawd if withdrawd else 0
	totaldd=total_gaind if total_gaind else 0
	remaind=int(totaldd)-int(wthdd)
	subj2=Subscription_plan.objects.get(month=6,typ="2")
	subj3=Subscription_plan.objects.get(month=12,typ="2")
	passwordform=form = User_account(request.user)
	saved_job=Saved_jobs.objects.filter(user=user)
	if request.method=="POST":
		form=User_profileForm(request.POST,instance=profile)
		if form.is_valid():
			form.save()
	subj2=Subscription_plan.objects.get(month=6,typ="2")
	subj3=Subscription_plan.objects.get(month=12,typ="2")
	sb=Subscribe.objects.get(user=user)
	subform=Subscribe_job_form(instance=sb)
	pay_req=Payment_requested.objects.filter(agent=user).order_by('-id')
			
	context={
	"subform":subform,
	"notf":notf,
	"requestForm":requestForm,
	"saved_job":saved_job,
	"subj2":subj2,
	"subj3":subj3,
	"chap":chap,
	"total_promo":total_promo,
	"total_promow":total_promow,
	"total_promod":total_promod,
	"total_gain":total_gain,
	"withdraw":wthd,
	"remain":remain,
	"total_gainw":total_gainw,
	"withdraww":wthdw,
	"remainw":remainw,
	"total_gaind":total_gaind,
	"withdrawd":wthdd,
	"remaind":remaind,
	"passwordform":passwordform,
	"educationForm":educationForm,
	"exprianceform":exprianceform,
	"education":education,
	"expriance":expriance,
	"profileForm":profileForm,
	"profile":profile,
	"subj2":subj2,
	"subj3":subj3,
	"payreq":pay_req

	}
	return render(request,"job/profile.html",context)
def addEexpriance(request):
	user=User.objects.get(username=request.user)
	if request.method=="POST":
		form=Expriance_form(request.POST)
		if form.is_valid():
			instance=form.save()
			instance.user=user
			instance.save()
			return redirect('job:profile')
		return redirect('job:profile')
	return redirect('job:profile')
def addEducation(request):
	user=User.objects.get(username=request.user)
	if request.method=="POST":
		form=Education_form(request.POST)
		if form.is_valid():
			instance=form.save()
			instance.user=user
			instance.save()
			return redirect('job:profile')
		return redirect('job:profile')
	return redirect('job:profile')

def all_testmonals(request):
	form=Testimon_form()
	if request.method=="POST":
		form=Testimon_form(request.POST)
		if form.is_valid():
			instance=form.save()
			if request.user.is_authenticated:
				usr=User.objects.get(username=request.user)
				instance.user=usr
				instance.save()
			else:
				usr=User.objects.get(id=4)
				instance.user=usr
				instance.save()
	testmon=Testimon.objects.filter()


	return render(request,"job/all_testmonals.html",{"form":form,"mon":testmon})
def logout_user(request):
	try:
		user=User.objects.get(username=request.user)
		if user is not None:
			logout(request)
			return redirect("job:login_user")
		
	    
	        
			
	
	except:
		pass





from django.views.decorators.http import require_POST

@require_POST
def filter_job(request):
    try:
        # Get all filter parameters from request.POST (not request.GET)
        title = request.POST.get('search', '')  # Changed from 'title' to 'search'
        company = request.POST.get('company', '')
        locations = request.POST.getlist('location', [])
        departments = request.POST.getlist('departments', [])
        job_types = request.POST.getlist('typ', [])
        min_salary = request.POST.get('mins', '')
        max_salary = request.POST.get('maxs', '')
        experience_levels = request.POST.getlist('exp', [])
        page = int(request.POST.get('page', 1))
        page_size = int(request.POST.get('pageSize', 10))
        sort_by = request.POST.get('sortBy', 'newest')  # Default to 'newest'

        # Start with base queryset
        jobs = Blog.objects.all()
        
        # Apply filters
        if title:
            jobs = jobs.filter(
                Q(title__icontains=title) |
                Q(text__icontains=title) |
                Q(company_name__title__icontains=title)
            )
        
        if company:
            jobs = jobs.filter(company_name__title__icontains=company)
        
        if locations:
            jobs = jobs.filter(locat__id__in=locations).distinct()
        
        if departments:
            jobs = jobs.filter(departiment__id__in=departments).distinct()
        
        if job_types:
            jobs = jobs.filter(typ__in=job_types)
        
        if min_salary:
            try:
                jobs = jobs.filter(salary__gte=float(min_salary))
            except ValueError:
                pass
        
        if max_salary:
            try:
                jobs = jobs.filter(salary__lte=float(max_salary))
            except ValueError:
                pass
        
        if experience_levels:
            exp_queries = Q()
            for exp in experience_levels:
                try:
                    exp = int(exp)
                    if exp == 0:  # Entry level
                        exp_queries |= Q(max_expriance__lte=2)
                    elif exp == 2:  # Mid level
                        exp_queries |= Q(max_expriance__gt=2, max_expriance__lte=5)
                    elif exp == 4:  # Senior level
                        exp_queries |= Q(max_expriance__gt=5, max_expriance__lte=10)
                    elif exp == 6:  # Executive
                        exp_queries |= Q(max_expriance__gt=10)
                except ValueError:
                    continue
            jobs = jobs.filter(exp_queries)
        
        # Apply sorting
        if sort_by == 'newest':
            jobs = jobs.order_by('-posted_at')
        elif sort_by == 'oldest':
            jobs = jobs.order_by('posted_at')
        elif sort_by == 'highest':
            jobs = jobs.order_by('-salary')
        elif sort_by == 'lowest':
            jobs = jobs.order_by('salary')
        elif sort_by == 'closing':
            jobs = jobs.order_by('dedline')
        else:
            jobs = jobs.order_by('-posted_at')  # Default sorting
        
        # Pagination
        paginator = Paginator(jobs, page_size)
        page_obj = paginator.get_page(page)
        
        data = {
            "jobs": [
                {
                    "id": record.id,
                    "title": record.title,
                    "locations": [{"id": loc.id, "title": loc.title} for loc in record.locat.all()],
                    "departments": [{"id": dep.id, "title": dep.title} for dep in record.departiment.all()],
                    "closing_date": record.dedline.isoformat() if record.dedline else None,
                    "closingDate": record.dedline.isoformat() if record.dedline else None,
                    "job_type": record.typ,
                    "type": record.typ,
                    "description": record.text,
                    "published_date": record.posted_at.isoformat(),
                    "created_at": record.posted_at.isoformat(),
                    "company_name": record.company_name.title if record.company_name else "",
                    "company": record.company_name.title if record.company_name else "",
                    "salary": str(record.salary) if record.salary else "",
                    "experience_level": record.max_expriance,
                    "experience": record.max_expriance,
                    "premium_job": record.premium_job,
                    "requirements": record.requirements,
                    "responsibilities": record.responsibilitie,
                    "location": ", ".join([loc.title for loc in record.locat.all()])
                }
                for record in page_obj.object_list
            ],
            "totalCount": paginator.count,
            "totalPages": paginator.num_pages,
            "currentPage": page,
            "success": True
        }
        return JsonResponse(data, safe=False)
        
    except Exception as e:
        return JsonResponse({
            "success": False,
            "error": str(e),
            "jobs": [],
            "totalCount": 0,
            "totalPages": 1,
            "currentPage": 1
        }, status=500)
    
    


def filter_jobdf(request):
	jobs = Blog.objects.all().order_by("-posted_at")
	data=[
	{
	"premium_job":record.premium_job,
	"id":record.id,
	"title":record.title,
	"location":[{
	"title":dep.title

	}
	for dep in record.locat.all()

	],
	"closingDate":record.dedline,
	"type":record.typ,
	"description":record.text,
	"publishedDate":record.posted_at,
	"organization":record.company_name.title,
	"category":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	],
	"maxexp":record.max_expriance,
	"minexp":record.max_expriance,
	"budget":record.salary,
	"benefits":record.benefits,
	"skill_to_have":record.skill_to_have,
	"requirements":[record.requirements],
	"responsibilitie":record.responsibilitie,
	"contact":[],
	"documents":[],
	"depart":[{
	"title":dep.title,
	"id":dep.id


	}
	for dep in record.departiment.all()

	]


	}
	for record in jobs
	]
	
	
	if request.method=="POST":
		title = request.POST.get('title', '')
		company = request.POST.get('company', '')
		locations = request.POST.getlist('location')
		departments = request.POST.getlist('departments')
		job_types = request.POST.getlist('typ')
		min_salary = request.POST.get('mins')
		max_salary = request.POST.get('maxs')
		experience_levels = request.POST.getlist('exp')
		
		if job_types:
			jobs = jobs.filter(typ__in=job_types)
			data=[
	{
	"premium_job":record.premium_job,
	"id":record.id,
	"title":record.title,
	"location":[{
	"title":dep.title

	}
	for dep in record.locat.all()

	],
	"closingDate":record.dedline,
	"type":record.typ,
	"description":record.text,
	"publishedDate":record.posted_at,
	"organization":record.company_name.title,
	"category":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	],
	"maxexp":record.max_expriance,
	"minexp":record.max_expriance,
	"budget":record.salary,
	"benefits":record.benefits,
	"skill_to_have":record.skill_to_have,
	"requirements":[record.requirements],
	"responsibilitie":record.responsibilitie,
	"contact":[],
	"documents":[],
	"depart":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	]


	}
	for record in jobs
	]
	        
		if departments:
			jobs = jobs.filter(departiment__id__in=departments).distinct()
			print(data)
			data=[
	{
	"premium_job":record.premium_job,
	"id":record.id,
	"title":record.title,
	"location":[{
	"title":dep.title

	}
	for dep in record.locat.all()

	],
	"closingDate":record.dedline,
	"type":record.typ,
	"description":record.text,
	"publishedDate":record.posted_at,
	"organization":record.company_name.title,
	"category":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	],
	"maxexp":record.max_expriance,
	"minexp":record.max_expriance,
	"budget":record.salary,
	"benefits":record.benefits,
	"skill_to_have":record.skill_to_have,
	"requirements":[record.requirements],
	"responsibilitie":record.responsibilitie,
	"contact":[],
	"documents":[],
	"depart":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	]


	}
	for record in jobs
	]
	        
		if locations:
			jobs = jobs.filter(locat__id__in=locations).distinct()
			data=[
	{
	"premium_job":record.premium_job,
	"id":record.id,
	"title":record.title,
	"location":[{
	"title":dep.title

	}
	for dep in record.locat.all()

	],
	"closingDate":record.dedline,
	"type":record.typ,
	"description":record.text,
	"publishedDate":record.posted_at,
	"organization":record.company_name.title,
	"category":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	],
	"maxexp":record.max_expriance,
	"minexp":record.max_expriance,
	"budget":record.salary,
	"benefits":record.benefits,
	"skill_to_have":record.skill_to_have,
	"requirements":[record.requirements],
	"responsibilitie":record.responsibilitie,
	"contact":[],
	"documents":[],
	"depart":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	]


	}
	for record in jobs
	]

	        
		if company:
			jobs = jobs.filter(company_name__title__icontains=company)
			data=[
	{
	"premium_job":record.premium_job,
	"id":record.id,
	"title":record.title,
	"location":[{
	"title":dep.title

	}
	for dep in record.locat.all()

	],
	"closingDate":record.dedline,
	"type":record.typ,
	"description":record.text,
	"publishedDate":record.posted_at,
	"organization":record.company_name.title,
	"category":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	],
	"maxexp":record.max_expriance,
	"minexp":record.max_expriance,
	"budget":record.salary,
	"benefits":record.benefits,
	"skill_to_have":record.skill_to_have,
	"requirements":[record.requirements],
	"responsibilitie":record.responsibilitie,
	"contact":[],
	"documents":[],
	"depart":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	]


	}
	for record in jobs
	]
	        
		if title:
			jobs = jobs.filter(title__icontains=title)
			data=[
	{
	"premium_job":record.premium_job,
	"id":record.id,
	"title":record.title,
	"location":[{
	"title":dep.title

	}
	for dep in record.locat.all()

	],
	"closingDate":record.dedline,
	"type":record.typ,
	"description":record.text,
	"publishedDate":record.posted_at,
	"organization":record.company_name.title,
	"category":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	],
	"maxexp":record.max_expriance,
	"minexp":record.max_expriance,
	"budget":record.salary,
	"benefits":record.benefits,
	"skill_to_have":record.skill_to_have,
	"requirements":[record.requirements],
	"responsibilitie":record.responsibilitie,
	"contact":[],
	"documents":[],
	"depart":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	]


	}
	for record in jobs
	]
		if min_salary:
			jobs = jobs.filter(salary__gte=min_salary)
		if max_salary:
			jobs = jobs.filter(salary__lte=max_salary)
			data=[
	{
	"premium_job":record.premium_job,
	"id":record.id,
	"title":record.title,
	"location":[{
	"title":dep.title

	}
	for dep in record.locat.all()

	],
	"closingDate":record.dedline,
	"type":record.typ,
	"description":record.text,
	"publishedDate":record.posted_at,
	"organization":record.company_name.title,
	"category":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	],
	"maxexp":record.max_expriance,
	"minexp":record.max_expriance,
	"budget":record.salary,
	"benefits":record.benefits,
	"skill_to_have":record.skill_to_have,
	"requirements":[record.requirements],
	"responsibilitie":record.responsibilitie,
	"contact":[],
	"documents":[],
	"depart":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	]


	}
	for record in jobs
	]
		if experience_levels:
			jobs = jobs.filter(min_expriance__in=experience_levels)
			print(data)
			data=[
	{
	"premium_job":record.premium_job,
	"id":record.id,
	"title":record.title,
	"location":[{
	"title":dep.title

	}
	for dep in record.locat.all()

	],
	"closingDate":record.dedline,
	"type":record.typ,
	"description":record.text,
	"publishedDate":record.posted_at,
	"organization":record.company_name.title,
	"category":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	],
	"maxexp":record.max_expriance,
	"minexp":record.max_expriance,
	"budget":record.salary,
	"benefits":record.benefits,
	"skill_to_have":record.skill_to_have,
	"requirements":[record.requirements],
	"responsibilitie":record.responsibilitie,
	"contact":[],
	"documents":[],
	"depart":[{
	"title":dep.title


	}
	for dep in record.departiment.all()

	]


	}
	for record in jobs
	]

		return JsonResponse(data,safe=False)
	else:
		return JsonResponse(data,safe=False)
	

	        
	
	


	
def subscription(request):
	subj2=Subscription_plan.objects.get(month=6,typ="2")
	subj3=Subscription_plan.objects.get(month=12,typ="2")
	
	subb2=Subscription_plan.objects.get(month=6,typ="1")
	subb3=Subscription_plan.objects.get(month=12,typ="1")
	context={
	"subj2":subj2,
	"subj3":subj3,
	"subb2":subb2,
	"subb3":subb3,
	}
	return render(request,"job/subscription.html",context)

def forgot(request,otp):
    try:
        user=User.objects.get(otp=otp)
        if request.method=="POST":
            password1=request.POST.get('password1',False)
            user.set_password(password1)
            uid="hwtet8"+user.first_name
            user.otp=uid
            user.save()
            messages.success(request,"Your Password Has Been Updated")
        
    except:
        messages.error(request,"Your Link Seem's expried")
      
    return render(request,"job/forgot_password.html")
def forgot_password(request):
	if request.method=="POST":
		try:
			email=request.POST.get('email',False)
			user=User.objects.get(email=email)
			if user is not None:
				tmp="job/forgotlink.html"
				otp=uuid.uuid4().hex[0:32]
				user.otp=otp
				user.save()
				ot=f"https://mastawekia.net/users/forgot/{otp}"
				#send_html(request,tmp,email,ot,user.first_name,user.last_name)
				send_welcome_email(email,user.username,ot)
				send_mail(
	    'Forgot password',
	    f"welcome {user.first_name} thank you for contacting us please use this link to forgot your password {ot} mastawekia.net \n thank you we if you need any help please let us now through our contact form thank always strive for better job to get better life mastawekia.net",
	    'help@mastawekia.net',
	    [email,],  # Actual recipient email
	    fail_silently=False,
	)

				
				#messages.success(request,f"email has been sent to your email {email} please visit and forgot your password")
				print("sent")
				return JsonResponse({"status":"success","message":"successfully sent"})
			else:
				return JsonResponse({"status":"error","message":"email You provided is not accossieted with any account"})
	           
		except:
			return JsonResponse({"status":"error","message":"email You provided is not accossieted with any account"})
	           
 
			
        
        	
	return render(request,"job/forgot_password.html")
	
