from django.contrib import admin
from django.urls import path
from . import views   # Import views from current directory

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create_account/', views.CAccount, name='create_account'),
    
]
