from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import redirect
from datetime import datetime
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from base.models import *

def sendemail(request,msg,email,subject):
    send_mail(
        subject,
        msg,
    settings.EMAIL_HOST_USER ,
        [email],
        fail_silently=False,
    )
    return redirect('base:home_page')


def send_html(request,tmp,emails,otp,fname,lname):
    fnm=fname+" "+lname
    context = {
  "receiver_name": fnm,
  "otp": otp,
  "profession": "Software Developer",
  "marital_status": "Divorced",
  "address": "Planet Earth",
  "year": 2024
}
    receiver_email = emails
    otp=otp
    texts="hello elias"
    template_name = tmp
    convert_to_html_content =  render_to_string(
    template_name=template_name,
    context=context
    )
    html_content=render_to_string(template_name,{'title':'hello elias',"text":texts})
    plain_message = strip_tags(html_content)

    email = EmailMultiAlternatives(
    f"Hello Dear {fnm}",
    plain_message,
    settings.EMAIL_HOST_USER,
    [receiver_email,]  ,
    )
    email.attach_alternative(convert_to_html_content,"text/html")
    
    return email.send()
def send_html_info(request,tmp,emails,otp,fname,lname,user):
  
    sub=Subscribe.objects.get(user=user)
    cat=Catagories.objects.get(name=sub.catagories)
    blog=Blog.objects.filter(max_expriance=sub.max_exp,min_expriance=sub.max_exp,salary=sub.salary,catagory=cat)
    fnm=fname+" "+lname
    context = {
  "receiver_name": fnm,
  "otp": otp,
  'blog':blog,
  "profession": "Software Developer",
  "marital_status": "Divorced",
  "address": "Planet Earth",
  "year": 2024
}
    receiver_email = emails
    otp=otp
    texts="hello elias"
    template_name = tmp
    convert_to_html_content =  render_to_string(
    template_name=template_name,
    context=context
    )
    html_content=render_to_string(template_name,{'title':'hello elias',"text":texts})
    plain_message = strip_tags(html_content)

    email = EmailMultiAlternatives(
    f"Hello Dear {fnm}",
    plain_message,
    settings.EMAIL_HOST_USER,
    [receiver_email,]  ,
    )
    email.attach_alternative(convert_to_html_content,"text/html")
    
    return email.send()
    