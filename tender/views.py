from django.shortcuts import render,redirect
from organization.models import *
from django.http import JsonResponse
from django.contrib.auth.models import User
from users.models import *
from django.db.models import Q,Sum
from django.core.paginator import Paginator
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
import uuid
from organization.forms import *
from users.forms import *
from base.models import *
from job.forms import *
from organization.models import *
from users.models import *
import uuid
from datetime import timedelta,datetime,date
from django.http import JsonResponse
import requests
from .forms import *
from django.contrib import messages
from django.views.decorators.csrf import csrf_exempt
bot_token="7681646908:AAHcLx2etIpjpRM1hIJG3y7SHaNd-XpQh6k"
# Create your views here.
def tender_home(request):
	#print(request.user.email)
	
	cata=Bid_catagory.objects.filter()
	loc=Location.objects.filter()
	subb3=Subscription_plan.objects.get(month=12,typ="1")
	chapa=False
	if request.user.is_authenticated:
		user=User.objects.get(username=request.user)
		chapad=Chapa_Data.objects.filter(user=user,typ=2,state="payed")
		chapa=chapad if chapad else False
	
	

	return render(request,"bid/tender_home.html",{"chapa":chapa,"bid":cata,"loc":loc,"subj3":subb3})
def tenderDetails(request):
	ch=Chereta.objects.filter().order_by('-published_date')[:3]
	
	chapa=None
	if request.user.is_authenticated:
		user=User.objects.get(username=request.user)
		chapad=Chapa_Data.objects.filter(user=user,typ=2,state="payed")
		chapa=chapad if chapad else False
		

	return render(request,"bid/tenderDetails.html",{'ch':ch,"chapa":chapa})
def aboutUs(request):
	return render(request,"bid/aboutUs.html")
def contactUs(request):
	if request.method=="POST":
		name=request.POST.get('name',False)
		email=request.POST.get("email",False)
		message=request.POST.get("message",False)
		subject=request.POST.get("subject",False)
		contact=Contact(username=name,email=email,message=message,subject=subject)
		contact.save()
		messages.success(request,"Thank you for ccontacting us we will find you shortly")
	return render(request,"bid/contactUs.html")
def bidViews(request):
	 
	return render(request,"bid/bidViews.html")
@login_required
def subscribe_bid(request):
	user=User.objects.get(username=request.user)
	sub3=Subscribe.objects.get_or_create(user=user)
	sub=Subscribe.objects.get(user=user)
	
	if request.method=="POST":
		form=Subscribe_bid_form(request.POST,instance=sub)
		if form.is_valid():
			form.save()
			return redirect("tender:profile")
	return redirect("tender:profile")
def profile(request):
	educationForm=Education_form()
	exprianceform=Expriance_form()
	passwordform=form = User_account(request.user)
	requestForm=PaymentRequest_form()
	user=User.objects.get(username=request.user)
	saved_bid=Saved_bids.objects.filter(user=user)
	chap=Chapa_Data.objects.filter(user=user,typ=2,state="payed")
	education=Education.objects.filter(user=user)
	expriance=Expriance.objects.filter(user=user)
	usrp=User_profile.objects.get_or_create(user=user)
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
	if request.method=="POST":
		form=User_profileForm(request.POST,instance=profile)
		if form.is_valid():
			form.save()

	
	subb2=Subscription_plan.objects.get(month=6,typ="1")
	subb3=Subscription_plan.objects.get(month=12,typ="1")
	sbd=Subscribe.objects.get_or_create(user=user)
	sb=Subscribe.objects.get(user=user)
	subform=Subscribe_bid_form(instance=sb)
	pay_req=Payment_requested.objects.filter(agent=user).order_by('-id')
			
	context={
	"requestForm":requestForm,
	"subform":subform,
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
	"payreq":pay_req,

	"educationForm":educationForm,
	"exprianceform":exprianceform,
	"education":education,
	"expriance":expriance,
	"profileForm":profileForm,
	"profile":profile,
	"saved_bid":saved_bid,
	"promo":promotion,
	"subb2":subb2,
	"subb3":subb3

	}
	return render(request,"bid/profile.html",context)

def bid_api_fetch(request):
	
	ch=Chereta.objects.filter().order_by('-published_date')
	data=[
	{
	"id":record.id,
	"title":record.title,
	"category":[{
	"title":cat.title
	}
	for cat in record.categor.all()
	],
	"location":record.loc.title,
	"premium_bid":record.premium_bid,
	
	"budget":record.budget,
	"publishedDate":record.published_date,
	"closingDate":record.closing_date,
	"organization": record.org.title,
	"description":record.description,
    
	"requirements":[record.requirements],
	"documents":[
                {
                "name":file.name,
                "size":file.size,
                "url":file.file.url

                }
                for file in record.document.all()
            ],
	"contact":[
	{
    "name":record.contact_person,
    "email":record.contact_email,
    "phone":record.contact_phone,
	}
   
	],
	}
	for record in ch

	]
	if request.method=="POST":
		
		company = request.POST.get('company', '')
		locations = request.POST.getlist('location')
		departments = request.POST.getlist('catagory')
		if company:
			ch=Chereta.objects.filter(org__title__icontains=company).order_by('-published_date')
			data=[
	{
	"id":record.id,
	"title":record.title,
	"category":[{
	"title":cat.title
	}
	for cat in record.categor.all()
	],
	"location":record.loc.title,
	"premium_bid":record.premium_bid,
	
	"budget":record.budget,
	"publishedDate":record.published_date,
	"closingDate":record.closing_date,
	"organization": record.org.title,
	"description":record.description,
    
	"requirements":[record.requirements],
	"documents":[
                {
                "name":file.name,
                "size":file.size,
                "url":file.file.url

                }
                for file in record.document.all()
            ],
	"contact":[
	{
    "name":record.contact_person,
    "email":record.contact_email,
    "phone":record.contact_phone,
	}
   
	],
	}
	for record in ch

	]
		if locations:
			ch=ch.filter(loc__id__in=locations)
			data=[
	{
	"id":record.id,
	"title":record.title,
	"category":[{
	"title":cat.title
	}
	for cat in record.categor.all()
	],
	"location":record.loc.title,
	"premium_bid":record.premium_bid,
	
	"budget":record.budget,
	"publishedDate":record.published_date,
	"closingDate":record.closing_date,
	"organization": record.org.title,
	"description":record.description,
    
	"requirements":[record.requirements],
	"documents":[
                {
                "name":file.name,
                "size":file.size,
                "url":file.file.url

                }
                for file in record.document.all()
            ],
	"contact":[
	{
    "name":record.contact_person,
    "email":record.contact_email,
    "phone":record.contact_phone,
	}
   
	],
	}
	for record in ch

	]
		if departments:
			ch=ch.filter(categor__id__in=departments)
			data=[
	{
	"id":record.id,
	"title":record.title,
	"category":[{
	"title":cat.title
	}
	for cat in record.categor.all()
	],
	"location":record.loc.title,
	"premium_bid":record.premium_bid,
	
	"budget":record.budget,
	"publishedDate":record.published_date,
	"closingDate":record.closing_date,
	"organization": record.org.title,
	"description":record.description,
    
	"requirements":[record.requirements],
	"documents":[
                {
                "name":file.name,
                "size":file.size,
                "url":file.file.url

                }
                for file in record.document.all()
            ],
	"contact":[
	{
    "name":record.contact_person,
    "email":record.contact_email,
    "phone":record.contact_phone,
	}
   
	],
	}
	for record in ch

	]
		return JsonResponse(data,safe=False)
	else:
		return JsonResponse(data,safe=False)
		
	
	
def bid_api_fetch_single(request):
	
	
	dat=Chereta.objects.filter().order_by('-published_date')
	data=[
	{
	"id":str(record.pk),
	"title":record.title,
	"category":[{
	"title":cat.title
	}
	for cat in record.categor.all()
	],
	"location":record.loc.title,
	"budget":record.budget,
	"publishedDate":record.published_date,
	"closingDate":record.closing_date,
	"organization": record.org.title,
	"description":record.description,
	"requirements":[record.requirements],
	"documents":[
                {
                "name":file.name,
                "size":file.size,
                "url":file.file.url

                }
                for file in record.document.all()
            ],
	"contact":[
	{
    "name":record.contact_person,
    "email":record.contact_email,
    "phone":record.contact_phone,
	}
   
	],
	}
	for record in dat

	]
	
	return JsonResponse(data,safe=False)
def save_bid(request,id):
	if request.user.is_authenticated:
		try:
			bid=Chereta.objects.get(id=id)
			user=User.objects.get(username=request.user)
			save_now=Saved_bids(bid=bid,user=user,title=bid.title)
			save_now.save()
			print("saved")
			return JsonResponse({"status":"success","message":"successfully saved"})
		
			
		except :
			print("already saved")
			return JsonResponse({"status":"error","message":"already saved"})
		
	else:
		return redirect('job:login_user')
def send_message(chats_id,msg):
    
    return requests.get(f"https://api.telegram.org/bot{bot_token}/sendMessage?chat_id={chats_id}&text={msg}")

@login_required
def getme(request):
    ch_id="5792653413"
    BOT_TOKEN = '7681646908:AAHcLx2etIpjpRM1hIJG3y7SHaNd-XpQh6k'
    #send_message(ch_id, "Welcome! You have been subscribed.")
    url=f"https://api.telegram.org/bot{BOT_TOKEN}/getUpdates"
    update = requests.get(url).json()
    user=User.objects.get(username=request.user)
    print(update)
    for msg in update['result']:
            chat_id=msg['message']['chat']['id']
            user.chat_id=chat_id
            user.save()
            print(chat_id)
           
            send_message(chat_id, "Welcome! You have been subscribed.")
            su=Subscriber(chat_id=chat_id,user=user)
            su.save()
            usr=Subscriber.objects.filter(chat_id=chat_id).count()
           
            
            if int(usr) >0:
                print(chat_id)
                send_message(chat_id, "Welcome! You have been subscribed.")
                messages.success(request,"Welcome! You have been subscribed.")
                typ=request.user.typ
                if typ == 1:
                	return redirect('tender:profile')
                else:
                	return redirect('job:profile')
      
    
    try:
        update = requests.get(url).json()
        user=User.objects.get(username=request.user)
        for msg in update['result']:
            chat_id=msg['message']['chat']['id']
            user.chat_id=chat_id
            user.save()
            print(chat_id)
            send_message(chat_id, f"Welcome {user.first_name}! You have been subscribed.")
            su=Subscriber(chat_id=chat_id)
            su.save()
            usr=Subscriber.objects.get(chat_id=chat_id)
            usr.user=user
            usr.save()
            
            if usr is not None:
               
                send_message(chat_id, f"Welcome {user.first_name}! You have been subscribed.")
                messages.success(request,f"Welcome {user.first_name}! You have been subscribed.")
                
                typ=request.user.typ
                if typ == 1:
                	return redirect('tender:profile')
                else:
                	return redirect('job:profile')   
            else:
                send_message(chat_id, "You are already subscribed or You are trying to subscribe our bot by other account we only allow one.")
                messages.error(request,"You are already subscribed or You are trying to subscribe our bot by other account we only allow one.")
        
    except:
        messages.error(request, "user by this id  already exists or You are trying to subscribe our bot by other account we only allow one.")
        send_message(chat_id, "user by this id  already exists or You are trying to subscribe our bot by other account we only allow one.")
                
   
    typ=request.user.typ
    if typ == 1:
        return redirect('tender:profile')
    else:
        return redirect('job:profile')
