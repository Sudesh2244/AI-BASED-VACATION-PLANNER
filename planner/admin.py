from django.contrib import admin
from django.contrib import admin
# In planner/admin.py
from .models import UserAccount  # remove user_login

admin.site.register(UserAccount)


