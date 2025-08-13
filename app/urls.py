from django.urls import path
from app.views import (
    TaskListView,
    TaskCreateView,
    TaskUpdateView,
    TaskDeleteView,
    toggle_task_status,
    TagListView,
    TagCreateView,
    TagUpdateView,
    TagDeleteView,
)

urlpatterns = [
    path("", TaskListView.as_view(), name="task-list"),
    path("add/", TaskCreateView.as_view(), name="task-create"),
    path("tasks/update/<int:pk>/", TaskUpdateView.as_view(), name="task-update"),
    path("tasks/delete/<int:pk>/", TaskDeleteView.as_view(), name="task-delete"),
    path("toggle/<int:pk>/", toggle_task_status, name="toggle-task"),
    path("tags/", TagListView.as_view(), name="tags-list"),
    path("tags/add/", TagCreateView.as_view(), name="tags-create"),
    path("tags/update/<int:pk>/", TagUpdateView.as_view(), name="tags-update"),
    path("tags/delete/<int:pk>/", TagDeleteView.as_view(), name="tags-delete"),
]


app_name = "app"