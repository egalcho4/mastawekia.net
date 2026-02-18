
from django.urls import path
from . import views
app_name="job"
urlpatterns = [
path('subscribe_job/',views.subscribe_job,name="subscribe_job"),
path('',views.home,name="home"),
path('forgot/<str:otp>',views.forgot,name="forgot"),
path('jobs/',views.job_home,name="job_home"),
path('job/<int:id>',views.jobsDetails,name="jobsDetails"),
path('auths/',views.login_user,name="login_user"),
path('auth/',views.register,name="register"),
path('all_testmonals/',views.all_testmonals,name="all_testmonals"),
path('profile/',views.profile,name="profile"),
path('authes/<int:id>',views.register_sub,name="register_sub"),
path('logout/',views.logout_user,name="logout_user"),
path('initiate_payment/',views.initiate_payment,name="initiate_payment"),
path('success_url/',views.success_url,name="success_url"),
path('addEexpriance/',views.addEexpriance,name="addEexpriance"),
path('addEducation/',views.addEducation,name="addEducation"),
path('filter_job/',views.filter_job,name="filter_job"),
path('subscription/',views.subscription,name="subscription"),
path('forgot_password/',views.forgot_password,name="forgot_password"),
path('saved_job/<int:id>',views.saved_job,name="saved_job"),
path('request_payement/',views.request_payement,name="request_payement"),
   
]
