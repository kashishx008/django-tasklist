from myapp import views
from django.urls import path

urlpatterns = [
    path('tasks/',views.task_list), #on this url render the serialized task_list as json
    path('tasks/<int:pk>/', views.task_detail, name='task-detail'),   # Handles GET, PUT, DELETE for a specific task
]
