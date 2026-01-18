from django.contrib import admin
from django.contrib.auth import get_user_model
from .models import ShippingAddress, Order, OrderItem


User = get_user_model

# Register your models here.
admin.site.register(ShippingAddress)
admin.site.register(Order)
admin.site.register(OrderItem)

# create an orderitem inline


class OrderItemInline(admin.StackedInline):
    # describe waht model you want to add
    model = OrderItem
    extra = 0


# extend our order model
class OrderAdmin(admin.ModelAdmin):
    model = Order
    # To add  date ordered in admin panel (its is not showing bcos you cant edit it)
    readonly_fields = ["date_ordered"]
    fields = ["user", "full_name", "email",
              "shipping_address", "amount_paid", "date_ordered", "shipped", "date_shipped"]
    inlines = [OrderItemInline]


# unregister and re-egister order model
admin.site.unregister(Order)
admin.site.register(Order, OrderAdmin)
