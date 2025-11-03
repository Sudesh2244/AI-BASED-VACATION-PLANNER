from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import UserAccount
import re
################## do not change any condition ##############################
# ✅ CREATE ACCOUNT VIEW
def CAccount(request):
    if request.method == "POST":
        fullname = request.POST.get('full_name', '').strip()
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()
        mobile_number = request.POST.get('mobile_number', '').strip()

        if not all([fullname, username, password, confirm_password, mobile_number]):
            messages.error(request, "All fields are required.")
            return redirect('create_account')

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect('create_account')

        if UserAccount.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('create_account')

        if UserAccount.objects.filter(mobile_number=mobile_number).exists():
            messages.error(request, "Mobile number already registered.")
            return redirect('create_account')

        user = UserAccount(
            fullname=fullname,
            username=username,
            password=make_password(password),
            mobile_number=mobile_number
        )
        user.save()

        messages.success(request, "Account created successfully! Please log in.")
        return redirect('login')

    return render(request, 'create_account.html')


def login(request):
    if request.method == "POST":
        login_input = request.POST.get("login_input")
        password = request.POST.get("password")

        try:
            # 1️⃣ Try to find by username or mobile
            user = UserAccount.objects.filter(username=login_input).first()
            user = UserAccount.objects.filter(mobile_number=login_input).first()
           # user = UserAccount.objects.filter(password=login_input).first()
            if not user:
                user = UserAccount.objects.filter(mobile_number=login_input).first()

            # 2️⃣ Validate password
            if user and check_password(password, user.password):
                # Store session manually (since we’re not using Django’s auth User)
              #  request.session["user_id"] = user.id
                request.session["username"] = user.username
                request.session["password"] = user.password

                messages.success(request, f"Welcome back, {user.fullname}!")
                return redirect("home")  # Change this to your home/dashboard route
            else:
                messages.error(request, "Invalid username, mobile, or password.")
                return redirect("login")

        except Exception as e:
            print(e)
            messages.error(request, "Something went wrong. Please try again.")
            return redirect("login")

    return render(request, "login.html")

# ✅ HOME VIEW
def home(request):
    
    return render(request, 'home.html')

def logout_view(request):
    # Remove all session data
    request.session.flush()
    messages.success(request, "You have been logged out successfully.")
    return redirect("login")  # Redirect to your login page