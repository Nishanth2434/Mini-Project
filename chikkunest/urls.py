from django.contrib import admin
from django.urls import path,include

admin.site.site_header = 'ChikkuNest Administration'
admin.site.site_title = 'ChikkuNest Admin Portal'
admin.site.index_title = 'Welcome to ChikkuNest Admin'

urlpatterns=[path('admin/',admin.site.urls),path('',include('marketplace.urls'))]

