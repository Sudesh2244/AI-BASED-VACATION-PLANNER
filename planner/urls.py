from django.contrib import admin
from django.urls import path
from . import views   # Import views from current directory

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login, name='login'),
    path('create_account/', views.CAccount, name='create_account'),
    path('home/', views.home, name='home'),
    path("logout/", views.logout_view, name="logout"),  # 👈 Add this line
     path('profile/', views.profile_view, name='profile'),

]
