from django.urls import path
from . import views
urlpatterns = [
    path('', views.Home.as_view(), name='home'),
    path('create_post/', views.PostCreateView.as_view(), name='create_post'),
    path('post_detail/<slug:slug>', views.PostDetailView.as_view(), name='post_detail'),
    path('post_update/<int:pk>', views.PostUpdateView.as_view(), name='post_update'),
    path('post_delete/<int:pk>', views.PostDeleteView.as_view(), name='post_delete'),
]
