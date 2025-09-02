from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.post_list, name='post-list'),
    path('post/<int:pk>/', views.post_detail, name='post-detail'),
    path('post/new/', views.post_new, name='post-new'),

    #user authentication urls
     path('signup/', views.signup_view, name='signup'),
     path('login/', auth_views.LoginView.as_view(template_name='blogapp/login.html'), name='login'),
     path('logout/', auth_views.LogoutView.as_view(next_page='post-list'), name='logout'),
     path('profile/edit/', views.edit_profile, name='edit-profile'),
     path('profile/<str:username>/', views.profile_view, name='profile'),
     
   
]
