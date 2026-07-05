from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Note,Category,Contact
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login as auth_login,logout
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required(login_url="/")
def home(request):

    categories = Category.objects.all()
    q = request.GET.get('q', '').strip()

    if q:
        notes = Note.objects.filter(category__name__icontains=q).order_by('-id')
    else:
        notes = Note.objects.all().order_by('-id')

    return render(request, "home.html", {
        "categories": categories,
        "notes": notes,
        "q": q,
    })

@login_required(login_url="/")
def about(request):
   return render(request,"about.html")


@login_required(login_url="/")
def contact(request):
  if request.method == "POST":
    name = request.POST.get('name')
    email = request.POST.get('email')
    subject = request.POST.get('subject')
    message = request.POST.get('message')

    

    Contact.objects.create(
      name=name,
      email=email,
      subject=subject,
      message=message
    )
    return redirect('contact')

  return render(request,'contact.html')  




@login_required(login_url="/")
def upload_note(request):
   if request.method == "POST":
     title = request.POST.get('title')
     category_id = request.POST.get("category")
     pdf_file = request.FILES.get('pdf')


     if not category_id:
         return redirect("/")


     category = Category.objects.get(id=category_id)


     Note.objects.create(
      title = title,
      category = category,
      pdf = pdf_file
     )

   return redirect('home')

   return render(request,"notes/home.html")


def login_view(request):

    if request.method == "POST":

        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user_obj = User.objects.get(email=email)

            username = user_obj.username

            user = authenticate(request, username=username, password=password)

            if user is not None:
                auth_login(request, user)
                return redirect("home")
            else:
                return render(request, "login.html", {
                    "error": "Invalid password"
                })

        except User.DoesNotExist:
            return render(request, "login.html", {
                "error": "Email not found"
            })

    return render(request, "login.html")
  


def register(request):

    if request.method == "POST":

        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        # check if email already exists
        if User.objects.filter(email=email).exists():
            return render(request, "register.html", {
                "error": "Email already taken"
            })

        User.objects.create_user(
            username = username,
            email=email,
            password=password
        )

        return redirect("/")

    return render(request, "register.html")


def logout_views(request):
    logout(request)
    return redirect("login_view")   