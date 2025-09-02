
from django.urls import path
from django.contrib.auth import views as auth_views
from .import views 
# from django.conf.urls.static import static



urlpatterns = [
    # path('', views.index, name='index'), 
                     
    path('', views.tweet_list, name='tweet_list'),         
    path('create/', views.create_tweet, name='tweet_create'), 
    path('<int:tweet_id>/edit/', views.tweet_edit, name='tweet_edit'),
    path('<int:tweet_id>/delete/', views.tweet_delete, name='tweet_delete'),
    path('login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    # path('login/', views.custom_login, name='login'),
    path('register/', views.register, name='register'),
    path("profile/<str:username>/", views.profile_view, name="profile"),
    path('<int:tweet_id>/like/', views.like_tweet, name='like_tweet'),
    path("<int:tweet_id>/comment/", views.add_comment, name="add_comment"),
    path("notifications/", views.notifications_redirect, name="notifications_redirect"),
    path("notification/<int:pk>/", views.notification_redirect, name="notification_redirect"),
    path('explore/', views.explore, name='explore'),
    path('search/', views.search_tweets, name='search_tweets'),
   

]






   


