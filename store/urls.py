from django.urls import path  # include
# from django.contrib.auth import views as auth_views
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('register/', views.register_user, name='register'),
    path('update_user/', views.update_user, name='update_user'),
    path('logout/', views.logout_user, name='logout'),
    path('login/', views.login_user, name='login'),
    path('update_password/', views.update_password, name='update_password'),
    path('update_info/', views.update_info, name='update_info'),
    path('search/', views.search, name='search'),
    path('product/<int:pk>', views.products, name='product'),
    path('category/<str:category_slug>', views.categories, name='category'),
    path('category_summary/', views.category_summary, name='category_summary'),

]
'''
if you want to use created view for login
path('login/', views.login_user, name='logout'),
path('logout/', views.logout_user, name='logout'),

class base view
path('login/', auth_views.LoginView.as_view(template_name='store/login.html'), name='login'),
path('logout/', auth_views.LogoutView.as_view(template_name='store/logout.html'),
name= 'logout'),
'''
