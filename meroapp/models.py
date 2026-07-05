from django.db import models

# Create your models here

class Category(models.Model):
    name = models.CharField(max_length=100)

class Note(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    pdf = models.FileField(upload_to="notes_pdfs/",null=True,blank=True)
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Contact(models.Model):
    SUBJECT_CHOICES = [
        ("general", "General Question"),
        ("upload", "Upload Issue"),
        ("download", "Download Issue"),
        ("report", "Report Content"),
        ("feedback", "Feedback"),
    ]

    name = models.CharField(max_length=255)
    email = models.EmailField()
    subject = models.CharField(max_length=20,choices=SUBJECT_CHOICES)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    

