from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('prod-page/', views.prod_page, name='prod-page'),
    path('shoe/<int:id>/', views.shoe_view, name='shoe-view'),
    path('alog/', views.alog, name='admin_login'),
    path('admin-logout/', views.admin_logout, name='admin_logout'),
    path('login/', views.user_login, name='user_login'),
    path('logout/', views.user_logout, name='user_logout'),
    path('forgot-password/', views.forgot_password, name='forgot_password'),
    path('reset-password/', views.reset_password, name='reset_password'),
    path('register/', views.user_register, name='user_register'),
    path('about/', views.about, name='about'),
    path('adash/', views.adash, name='adash'),
    path('adash/edit/<int:id>/', views.edit_shoe, name='edit_shoe'),
    path('adash/delete/<int:id>/', views.delete_shoe, name='delete_shoe'),
]
