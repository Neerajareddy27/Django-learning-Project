from django.contrib import admin
from api.models import User,Product,Order,OrderItem

class OrderIemInline(admin.TabularInline):
    model = OrderItem
    
class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderIemInline]    
    
admin.site.register(Order, OrderAdmin)    

# Register your models here.
