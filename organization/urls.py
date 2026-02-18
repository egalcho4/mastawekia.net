
from django.urls import path
from . import views
app_name="org"
urlpatterns = [
path('register/',views.company_register,name="company_register"),
path('aprovalpage/',views.organization_home,name="organization_home"),
path('dashborad/',views.dashborad,name="dashborad"),
path('manage_jobs/',views.manage_jobs,name="manage_jobs"),
path('tender_post/',views.tender_post,name="tender_post"),
path('post_job/',views.post_job,name="post_job"),
path('update_job/<int:id>',views.update_job,name="update_job"),
path('delete_job/<int:id>',views.delete_job,name="delete_job"),
path('manage_location/',views.manage_location,name="manage_location"),
path('register_location/',views.register_location,name="register_location"),
path('register_catagory/',views.register_catagory,name="register_catagory"),
path('manage_catagory/',views.manage_catagory,name="manage_catagory"),
path('add_description_to_job/<int:id>',views.add_description_to_job,name="add_description_to_job"),
path('post_bid/',views.post_bid,name="post_bid"),
path('bid_catagory/',views.bid_catagory,name="bid_catagory"),
path('register_bid_catagory/',views.register_bid_catagory,name="register_bid_catagory"),
path('delete_job_catagory/<int:id>',views.delete_job_catagory,name="delete_job_catagory"),
path('responsibility/<int:id>',views.upload_job_image,name="upload_job_image"),
path('add_requirements/<int:id>',views.add_requirements,name="add_requirements"),
path('skill_to_have/<int:id>',views.skill_to_have,name="skill_to_have"),
path('benefits_to_gain/<int:id>',views.benefits_to_gain,name="benefits_to_gain"),
path('add_bid_description/<int:id>',views.add_bid_description,name="add_bid_description"),
path('add_bid_requirements/<int:id>',views.add_bid_requirements,name="add_bid_requirements"),
path('add_documents_tobid/<int:id>',views.add_documents_tobid,name="add_documents_tobid"),


   
]
