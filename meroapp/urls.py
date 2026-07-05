from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path("",views.login_view,name='login_view'),
    path("home/",views.home,name="home"),
    path("about/",views.about,name='about'),
    path("contact/",views.contact,name='contact'),
    path("upload/",views.upload_note,name='upload'),
    path("register/",views.register,name='register'),
    path("logout/",views.logout_views,name="logout_views")
  

]