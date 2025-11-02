
# from django.shortcuts import render, redirect
# from django.contrib import messages
# from .models import UserAccount


# def login(request):
#     return render(request, 'login.html')

# from django.shortcuts import render, redirect
# from django.contrib import messages
# from django.contrib.auth.hashers import make_password
# from .models import UserAccount

# def user_login(request):  # renamed to avoid conflict
#     return render(request, 'login.html')

# def dashboard(request):
#     return render(request, 'dashboard.html')

# def CAccount(request):
#     if request.method == "POST":
#         fullname = request.POST.get('full_name')
#         username = request.POST.get('username')
#         password = request.POST.get('password')
#         confirm_password = request.POST.get('confirm_password')
#         mobile_number = request.POST.get('mobile_number')

#         # Validation
#         if not all([fullname, username, password, confirm_password, mobile_number]):
#             messages.error(request, "All fields are required.")
#             return redirect('create_account')

#         if password != confirm_password:
#             messages.error(request, "Passwords do not match!")
#             return redirect('create_account')

#         if UserAccount.objects.filter(username=username).exists():
#             messages.error(request, "Username already taken.")
#             return redirect('create_account')

#         if UserAccount.objects.filter(mobile_number=mobile_number).exists():
#             messages.error(request, "Mobile number already registered.")
#             return redirect('create_account')

#         # Save user
#         user = UserAccount(
#             fullname=fullname,
#             username=username,
#             password=make_password(password),
#             mobile_number=mobile_number
#         )
#         user.save()

#         messages.success(request, "Account created successfully! Please log in.")
#         return redirect('login')

#     return render(request, 'create_account.html')
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from .models import UserAccount


# ✅ LOGIN VIEW
def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = UserAccount.objects.get(username=username)
            if check_password(password, user.password):
                # Save session (for future dashboard)
                request.session['user_id'] = user.id
                request.session['username'] = user.username

                messages.success(request, f"Welcome back, {user.fullname}!")
                # Temporarily redirect to success page (no dashboard yet)
                return render(request, 'login_success.html', {'user': user})
            else:
                messages.error(request, "Invalid password. Please try again.")
        except UserAccount.DoesNotExist:
            messages.error(request, "Username not found. Please create an account.")

    return render(request, 'login.html')


# ✅ CREATE ACCOUNT VIEW
def CAccount(request):
    if request.method == "POST":
        fullname = request.POST.get('full_name')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        mobile_number = request.POST.get('mobile_number')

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

        # Create new user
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
