from django.urls import path
from . import views

urlpatterns = [
    # path('', views.upload_resume, name='upload_resume'),
    # path('result/<int:pk>/', views.result_view, name='result_view'),
    # path('register/', views.register, name='register'),
    path('', views.upload_resume, name='upload_resume'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('result/<int:pk>/', views.result_view, name='result_view'),
    path('history/', views.history_view, name='history'),
    path('delete/<int:pk>/', views.delete_resume, name='delete_resume'),
    path('register/', views.register, name='register'),
]
