from django.contrib import admin
from django.urls import path
from . import views

app_name = "meroapp"

urlpatterns = [
    path("home/",views.home,name="home"),
    path("about/",views.about,name='about'),
    path("contact/",views.contact,name='contact'),
    path("upload/",views.upload_note,name='upload'),
    path("download_note/<int:note_id>/",views.download_note,name='download_note'),
    path("edit_pdf/<int:note_id>/",views.edit_pdf,name='edit_pdf'),
    path("delete_pdf/<int:note_id>/",views.delete_pdf,name='delete_pdf'),
]