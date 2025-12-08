from django.contrib import admin
from django.urls import path
from . import views   # Import views from current directory

urlpatterns = [
    # 🧭 Core Pages
    path('admin/', admin.site.urls),
    path('', views.login, name='login'),
    path('create_account/', views.CAccount, name='create_account'),
    path('home/', views.home, name='home'),
    path('logout/', views.logout_view, name='logout'),

    # 👤 Profile & Email Verification
    path('profile/', views.profile_view, name='profile'),
    

    # 🔐 Forgot Password Flow
    path('forgot-password/', views.forgot_password_request, name='forgot_password'),
    path('verify-otp/', views.verify_otp, name='verify_otp'),
    path('reset-password/', views.reset_password, name='reset_password'),


    path('animation/', views.animation, name='animation'),#animation
]
