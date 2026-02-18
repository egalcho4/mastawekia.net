from allauth.account.adapter import DefaultAccountAdapter
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from allauth.account.models import EmailAddress
from django.shortcuts import resolve_url
from django.contrib.auth.models import User
from django.contrib.auth import get_user_model
from django.shortcuts import render,redirect
User = get_user_model()

class CustomAccountAdapter(DefaultAccountAdapter):
    def get_connect_redirect_url(self,request,socialaccount):
        return redirect("user:afterlogin")
    def get_signup_redirect_url(self, request):
        return resolve_url("profile-onboarding") 

    
    
class SocialAccountAdapter(DefaultSocialAccountAdapter):
    def pre_social_login(self, request, sociallogin):
        email = sociallogin.account.extra_data.get("email")
        
        if not email:
            return
        else:
            usr=User.objects.get_or_create(email=email)
        
        if not sociallogin.is_existing:
            existing_user = User.objects.filter(email=email).first()
            if existing_user:
                sociallogin.connect(request, existing_user)
        
        if sociallogin.is_existing: 
            user = sociallogin.user

            email_address, created = EmailAddress.objects.get_or_create(user=user, email=email)
            if not email_address.verified:
                email_address.verified = True
                email_address.save()
                
                
    def save_user(self, request, sociallogin, form=None):
        user = super().save_user(request, sociallogin, form)
        email = user.email
        user=User.objects.get_or_create(email=email)
        
        email_address, created = EmailAddress.objects.get_or_create(user=user,email=email)
        if not email_address.verified:
            email_address.verified = True
            email_address.save()
            
        return redirect("user:afterlogin")