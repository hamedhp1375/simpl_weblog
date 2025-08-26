from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import User  # وارد کردن مدل

admin.site.register(User)  # ثبت مدل در ادمین