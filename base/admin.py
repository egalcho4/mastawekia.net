from django.contrib import admin
from django.contrib.auth.models import User
from .models import *

admin.site.register(Bank_account)
admin.site.register(Configuration)
admin.site.register(Education_level)
class User_search(admin.ModelAdmin):
    list_display =  ['title','company','dedline', 'location', 'salary']
    search_fields = ['title','company','dedline', 'location', 'salary']
    fieldsets = [
    ('Basic Info', {
        'fields': (('title'), ('company'), ('dedline'), ('location'), ('salary'),)
    }),
    ('Targets', {
        'fields': (('departiment'), ('level'), ('company_name'), ('premium_job'), ('description_only'),)
    }),
    ('Help info', {
        'fields': (('typ'), ('min_expriance'), ('max_expriance'),)
    }),
    ('Description', {
        'fields': (('text'),)
    }),
    ('benefits', {
        'fields': (('benefits'),)
    }),
    ('skill_to_have', {
        'fields': (('skill_to_have'),)
    }),
    ('requirements', {
        'fields': (('requirements'),)
    }),
    ('responsibility', {
        'fields': (('responsibilitie'),)
    }),
]
admin.site.register(Blog,User_search)
class dep_search(admin.ModelAdmin):
    list_display =  ['title','catagory']
    search_fields = ['title','catagory']
admin.site.register(Departiment,dep_search)
class cat_search(admin.ModelAdmin):
    list_display =  ['name','created_at']
    search_fields = ['name','created_at']
admin.site.register(Catagories,cat_search)
admin.site.register(Location)
admin.site.register(User_skill)
admin.site.register(Promotion)
admin.site.register(Company)
admin.site.register(Upload_FileJob)

    
