from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('album/<int:album_id>/', views.album_detail, name='album_detail'),
    path('album/<int:album_id>/add_review/', views.add_review, name='add_review'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('add_album/', views.add_album, name='add_album'),
]
