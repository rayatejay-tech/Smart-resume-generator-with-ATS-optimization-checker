from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('download/<int:id>/', views.download_resume, name='download_resume'),
    path('edit/<int:id>/', views.edit_resume, name='edit_resume'),
    path('delete/<int:id>/', views.delete_resume, name='delete_resume'),

]