from django.contrib import admin
from django.contrib.auth import get_user_model
from .models import Products, Category, Customer, Order, Profile

# Register your models here.
User = get_user_model()


admin.site.register(Products)
admin.site.register(Category)
admin.site.register(Customer)
admin.site.register(Order)
admin.site.register(Profile)

# to mix profile info and user info


class ProfileInline(admin.StackedInline):
    model = Profile
    # extend user model


class UserAdmin(admin.ModelAdmin):
    model = User
    field = ['username', 'firstname', 'lastname', 'email']
    inlines = [ProfileInline]


# to unregister new model
admin.site.unregister(User)

# to re-register new one
admin.site.register(User, UserAdmin)
