from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from shortener import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.landing, name='landing'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='shortener/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('home/', views.home, name='home'),
    path('<str:code>/', views.redirect_url, name='redirect_url'),
]
