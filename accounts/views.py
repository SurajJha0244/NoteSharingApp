from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login as auth_login,logout

# Create your views here.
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
                return redirect("meroapp/home")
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

def logout_view(request):
    logout(request)
    return redirect("accounts:login")