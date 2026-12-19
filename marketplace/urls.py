from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
urlpatterns=[path('',views.home,name='home'),path('services/',views.discover,name='discover'),path('services/<int:pk>/',views.detail,name='detail'),path('register/',views.register,name='register'),path('login/',auth_views.LoginView.as_view(template_name='login.html'),name='login'),path('logout/',auth_views.LogoutView.as_view(),name='logout'),path('dashboard/',views.dashboard,name='dashboard'),path('become-provider/',views.become_provider,name='become_provider'),path('book/<int:pk>/',views.book,name='book'),path('booking/<int:pk>/update/',views.update_booking,name='update_booking'),path('booking/<int:pk>/review/',views.review,name='review')]
