from django.urls import path
from . import views
urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('complete/<int:task_id>/', views.complete_task, name='complete_task'),
]
