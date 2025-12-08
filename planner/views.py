from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.core.mail import send_mail
from django.conf import settings
from .models import UserAccount, EmailOTP
import random


################## CREATE ACCOUNT ##############################
def CAccount(request):
    if request.method == "POST":
        fullname = request.POST.get('full_name', '').strip()
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()
        confirm_password = request.POST.get('confirm_password', '').strip()
        mobile_number = request.POST.get('mobile_number', '').strip()
        email = request.POST.get('email', '').strip()

        # Validation
        if not all([fullname, username, password, confirm_password, mobile_number, email]):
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

        if UserAccount.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('create_account')

        # ✅ Create user directly, mark as verified
        user = UserAccount(
            fullname=fullname,
            username=username,
            password=make_password(password),
            mobile_number=mobile_number,
            email=email,
    
        )
        user.save()

        messages.success(request, "Account created successfully! You can now log in.")
        return redirect('login')

    return render(request, 'create_account.html')


################## LOGIN ##############################
def login(request):
    if request.method == "POST":
        username_input = request.POST.get("username_input", "").strip()
        phone_input = request.POST.get("phone_input", "").strip()
        password = request.POST.get("password", "").strip()

        login_input = username_input or phone_input

        try:
            user = UserAccount.objects.filter(username__iexact=login_input).first()
            if not user:
                user = UserAccount.objects.filter(mobile_number=login_input).first()

            if user and check_password(password, user.password):
                request.session["user_id"] = user.id
                request.session["username"] = user.username
                messages.success(request, f"Welcome back, {user.fullname}!")
                return redirect("animation")

            messages.error(request, "Invalid username, mobile number, or password.")
            return redirect("login")

        except Exception as e:
            print("Login error:", e)
            messages.error(request, "Something went wrong.")
            return redirect("login")

    return render(request, "login.html")


################## HOME + LOGOUT + PROFILE ##############################
def home(request):
    return render(request, 'home.html')


def logout_view(request):
    request.session.flush()
    messages.success(request, "You have been logged out successfully.")
    return redirect("login")


def profile_view(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("login")

    try:
        user = UserAccount.objects.get(id=user_id)
    except UserAccount.DoesNotExist:
        return redirect("login")

    return render(request, "profile.html", {"user": user})


################## EMAIL OTP SYSTEM (FORGOT PASSWORD ONLY) ##############################
def send_otp_email(user, purpose):
    otp = str(random.randint(100000, 999999))
    EmailOTP.objects.create(user=user, otp_code=otp, purpose=purpose)

    subject = "Your OTP Code — RedKnot"
    message = f"""
Dear {user.fullname},

Your One-Time Password (OTP) is: {otp}

Use this OTP to reset your password. It will expire soon for your security.

If you didn’t request this, please ignore this email.

Best regards,
RedKnot Team
"""
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [user.email]

    try:
        send_mail(
            subject,
            message,
            from_email,
            recipient_list,
            fail_silently=False   # ✅ ensures errors are raised instead of silently ignored
        )
        print(f"✅ OTP {otp} sent successfully to {user.email}")
    except Exception as e:
        print("❌ Email sending failed:", e)

################## FORGOT PASSWORD ##############################
def forgot_password_request(request):
    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        user = UserAccount.objects.filter(email=email).first()

        if user:
            send_otp_email(user, purpose='forgot')
            messages.success(request, "OTP sent to your registered email.")
            return redirect('verify_otp')
        else:
            messages.error(request, "No account found with this email.")
            return redirect('forgot_password')

    return render(request, "forgot_password.html")


################## VERIFY OTP (FOR PASSWORD RESET) ##############################
def verify_otp(request):
    if request.method == "POST":
        otp = request.POST.get("otp", "").strip()

        # Directly verify OTP (no email check)
        record = EmailOTP.objects.filter(otp_code=otp, purpose='forgot').last()

        if record:
            # Save related email to session for password reset
            request.session["reset_email"] = record.user.email
            messages.success(request, "OTP verified. Now reset your password.")
            return redirect('reset_password')
        else:
            messages.error(request, "Invalid or expired OTP.")
            return redirect('verify_otp')

    return render(request, "verify_otp.html")

################## RESET PASSWORD ##############################
def reset_password(request):
    if request.method == "POST":
        new_pass = request.POST.get("password", "").strip()
        confirm_pass = request.POST.get("confirm_password", "").strip()
        email = request.session.get("reset_email")

        if not email:
            messages.error(request, "Session expired. Please request OTP again.")
            return redirect('forgot_password')

        if new_pass != confirm_pass:
            messages.error(request, "Passwords do not match.")
            return redirect('reset_password')

        user = UserAccount.objects.filter(email=email).first()
        if user:
            user.password = make_password(new_pass)
            user.save()
            del request.session["reset_email"]
            messages.success(request, "Password reset successful! Please login.")
            return redirect('login')

    return render(request, "reset_password.html")
# animation for home page
def animation(request):
    return render(request, "animation.html")