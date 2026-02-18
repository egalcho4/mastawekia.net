from django.shortcuts import render,redirect
# payments/views.py
from django.contrib.auth import authenticate,login,logout
import requests
from django.conf import settings
from django.http import JsonResponse
from datetime import datetime,timedelta
from django.contrib.auth.decorators import login_required
import uuid
from .models import *
from django.contrib.auth.models import User
from .forms import *
from django.contrib import messages
from django.contrib.auth import update_session_auth_hash
def is_ajax(request):
    return request.META.get('HTTP_X_REQUESTED_WITH') == 'XMLHttpRequest'
def select_not_method(request):
    user=User.objects.get(username=request.user)
    not_method=Not_method.objects.get_or_create(user=user)
    if request.method=="POST":
        email=request.POST.get("email")
        sms=request.POST.get('sms')
        telegram=request.POST.get("telegram")
        
        obj=Not_method.objects.get(user=user)
        obj.sms=sms
        obj.telegram=telegram
        obj.email=email
        obj.save()
        return JsonResponse({"status":"success","message":"successfully saved"})
    if is_ajax(request=request):
        obj=Not_method.objects.get(user=user)
        data={
        "email":obj.email,
        "sms":obj.sms,
        "telegram":obj.telegram,
        }
        return JsonResponse(data,safe=False)
@login_required
def proccessing_payments(request):
    user=User.objects.get(username=request.user)
    if request.method=="POST":
        chapa=Chapa_Data.objects.get_or_create(user=user)
        chap=Chapa_Data.objects.get(user=user)

        amount=request.POST.get('amount',False)
        typ=request.POST.get('typ',False)
        sub_day=request.POST.get('sub_day',False)
        today=datetime.now()
        sm=int(sub_day)
        end_date=today+timedelta(days=sm)
        ref_id=uuid.uuid4()
        if chap.state == "payed" and chap.sub_day>=1:
            messages.success(request,"you are already subscribed")
            if chap.typ == 2:
                return redirect("tender:tender_home")
            else:
                return redirect("job:job_home")
            
        else:
            chap.amount=amount
            chap.sub_day=sm
            chap.typ=typ
            chap.end_date=end_date
            chap.first_name=user.first_name
            chap.last_name=user.last_name
            chap.save()
    bank=Bank_account.objects.filter()
    return render(request,"job/proccessing_payments.html",{"bank":bank})
@login_required
def transferTobank(request,id):
    bank=Bank_account.objects.get(id=id)
    user=User.objects.get(username=request.user)
    obj=Payment_through_bank.objects.get_or_create(user=user)
    transf=Payment_through_bank.objects.get(user=user)
    chap=Chapa_Data.objects.get(user=user)
    chap.pmethod="bank"
    chap.save()
    transf.chapa=chap
    transf.save()
    form=Transfer_to_banck_form(instance=transf)
    if request.method=="POST":
        form=Transfer_to_banck_form(request.POST,request.FILES,instance=transf)
        if form.is_valid():
            form.save()
            messages.success(request,"You are successfully uploaded wait,we will respond you with in 10 minutes if not contact help center")
    return render(request,"job/transferTobank.html",{"form":form,"bank":bank,"transf":transf,"chapa":chap})



def changePassword(request):
    if request.method == 'POST':
        cpassword=request.POST.get("cpassword",False)
        npassword=request.POST.get("npassword",False)
        rpassword=request.POST.get("rpassword",False)
        username=request.user
        user=authenticate(username=username,password=cpassword)
        if user is not None:
            user_obj=User.objects.get(username=request.user)
            if npassword==rpassword:
                user_obj.set_password(npassword)
                user_obj.save()
                logout(request)
                messages.success(request, 'Your password is has been chenged successfully')
            else:
                messages.success(request, 'Your password is not match!')
                if request.user.typ == 2:
                    return redirect("job:profile")
                else:
                    return redirect("tender:profile")
        else:
            messages.success(request, 'Current password is not match')
            if request.user.typ == 2:
                return redirect("job:profile")
            else:
                return redirect("tender:profile")

            
            
    return redirect('job:login_user')

def initiate_payment(request):
    if request.method == "POST":
        user = User.objects.get(username=request.user)
        chap = Chapa_Data.objects.get(user=user)
        config = Configuration.objects.get(id=1)
        
        # Get phone number and convert to 10-digit format starting with 0
        phone = user.username
        
        # Remove any non-digit characters first
        phone_digits = ''.join(filter(str.isdigit, phone))
        
        # Convert to 10-digit format starting with 0
        if phone_digits:
            # If it's longer than 10 digits, take last 9 digits and add 0 at beginning
            if len(phone_digits) > 10:
                phone_digits = '0' + phone_digits[-9:]
            # If it's exactly 10 digits but doesn't start with 0, make it start with 0
            elif len(phone_digits) == 10 and not phone_digits.startswith('0'):
                phone_digits = '0' + phone_digits[1:]
            # If it's less than 10 digits, pad with zeros after the initial 0
            elif len(phone_digits) < 10:
                phone_digits = '0' + phone_digits.zfill(9)
            # If it's already 10 digits starting with 0, keep as is
        else:
            # Default fallback if no phone digits found
            phone_digits = '0000000000'

        url = "https://api.chapa.co/v1/transaction/initialize"
        token = config.chapa_id #"CHASECK-nCYMnzrtgb7jo6AVqENSVtiDqjwOwVe5" #config.chapa_id #"CHASECK_TEST-NEnAQaodasewQvyXqs7B3Nen4lvsSNL9"  # 

        # Headers and payload
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        }
        payload = {
            "amount": chap.amount,
            "currency": "ETB",
            "email": user.email,
            "callback_url": "https://mastawekia.net/success_url",
            "return_url": "https://mastawekia.net/success_url",
            "first_name": user.first_name,
            "last_name": user.last_name,
            "phone_number": phone_digits,  # Use the formatted phone number
        }

        # Make the request
        response = requests.post(url, json=payload, headers=headers)
        data = response.json()
        print(data)

        # Redirect user to Chapa payment page
        if response.status_code == 200:
            url = data['data']['checkout_url']
            return redirect(url)
        else:
            return JsonResponse({"error": "Failed to initiate payment", 'status': response.status_code})

    return JsonResponse({"error": "Invalid request"}, status=400)
  

def initiate_withdraw(request):
	token="CHASECK_TEST-NEnAQaodasewQvyXqs7B3Nen4lvsSNL9"
	if request.method == 'POST':
	   amount=request.POST.get("amount")
	   acount="1000298754952" #request.POST.get("bank_code")
	   description="hello "
	   url = "https://api.chapa.co/v1/transfer/bank"
	   headers = {
           'Authorization': f'Bearer {token}',
           'Content-Type': 'application/json',
       }

	   data = {
           "amount": amount,
           "account_bank": "CBETETA",
           "account_number": acount,
           "description": description,
           "currency": "ETB",
       }
	  
	   response = requests.post(url, json=data, headers=headers)
	   return JsonResponse(response.json())
	else:
		return JsonResponse({"error": "This method is not allowed"}, status=405)
def afterlogin(request):
    return render(request,"job/afterlogin.html")
   
	   
	   

	   
       
   
       	
       
       
       
       
   
       

   


       

  
   




