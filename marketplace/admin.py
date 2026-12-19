from django.contrib import admin
from .models import Category,Provider,Booking,Review
@admin.register(Provider)
class ProviderAdmin(admin.ModelAdmin):
 list_display=('business_name','category','city','verified');list_filter=('verified','category','city');search_fields=('business_name','city')
admin.site.register(Category)
admin.site.register(Booking)
admin.site.register(Review)
