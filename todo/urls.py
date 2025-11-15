from django.urls import path

from .views import *

urlpatterns = [
    path("", home_view, name = "home"),
    path('tasks/', TaskList.as_view(), name = "tasks"),
    path("task-detail/<int:pk>/", TaskDetail.as_view(), name= "task_detail"),
    path("create-task/", create_task_view, name= "create_task"),
    path("edit_task/<int:id>/", edit_task_view, name= "edit_task"),
    path("delete_task/<int:id>/", delete_task_view, name= "delete_task"),
    path("edit-profile/", edit_profile, name = "edit_profile")
]
