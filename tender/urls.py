
from django.urls import path
from . import views
app_name="tender"
urlpatterns = [
path('tenders/',views.tender_home,name="tender_home"),
path('tender/',views.tenderDetails,name="tenderDetails"),
path('aboutus/',views.aboutUs,name="aboutUs"),
path('contact/',views.contactUs,name="contactUs"),
path('bidViews/',views.bidViews,name="bidViews"),
path('bid_api_fetch',views.bid_api_fetch,name="bid_api_fetch"),
path('bid_api_fetch_single/',views.bid_api_fetch_single,name="bid_api_fetch_single"),
path('profile/',views.profile,name="profile"),
path('save_bid/<int:id>',views.save_bid,name="save_bid"),
path('getme/',views.getme,name="getme"),
path('subscribe_bid/',views.subscribe_bid,name="subscribe_bid"),
]
