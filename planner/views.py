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

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from .models import UserAccount

def login(request):
    if request.method == "POST":
        username_input = request.POST.get("username_input", "").strip()
        phone_input = request.POST.get("phone_input", "").strip()
        password = request.POST.get("password", "").strip()

        login_input = username_input or phone_input

        try:
            user = None
            user = UserAccount.objects.filter(username__iexact=login_input).first()
            if not user:
                user = UserAccount.objects.filter(mobile_number=login_input).first()

            if user and check_password(password, user.password):
                request.session["user_id"] = user.id
                request.session["username"] = user.username
                messages.success(request, f"Welcome back, {user.fullname}!")
                return redirect("home")

            messages.error(request, "Invalid username, mobile number, or password.")
            return redirect("login")

        except Exception as e:
            print("Login error:", e)
            messages.error(request, "Something went wrong.")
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
def profile_view(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("login")

    try:
        user = UserAccount.objects.get(id=user_id)
    except UserAccount.DoesNotExist:
        return redirect("login")

    return render(request, "profile.html", {"user": user})
