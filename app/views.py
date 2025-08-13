from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from app.models import Task, Tag
from app.forms import TaskForm, TagForm


class TaskListView(ListView):
    model = Task
    template_name = "app/index.html"
    context_object_name = "task_list"

    def get_queryset(self):
        return Task.objects.all().order_by("is_completed", "-created_at")


class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm
    template_name = "app/create_task.html"
    success_url = reverse_lazy("app:task-list")


class TaskUpdateView(UpdateView):
    model = Task
    form_class = TaskForm
    template_name = "app/create_task.html"
    success_url = reverse_lazy("app:task-list")


class TaskDeleteView(DeleteView):
    model = Task
    template_name = "app/task_confirm_delete.html"
    success_url = reverse_lazy("app:task-list")


def toggle_task_status(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.is_completed = not task.is_completed
    task.save()
    return redirect("app:task-list")


class TagListView(ListView):
    model = Tag
    template_name = "app/tags.html"
    context_object_name = "tags"


class TagCreateView(CreateView):
    model = Tag
    form_class = TagForm
    template_name = "app/add_tag.html"
    success_url = reverse_lazy("app:tags-list")


class TagUpdateView(UpdateView):
    model = Tag
    form_class = TagForm
    template_name = "app/add_tag.html"
    success_url = reverse_lazy("app:tags-list")


class TagDeleteView(DeleteView):
    model = Tag
    template_name = "app/tag_confirm_delete.html"
    success_url = reverse_lazy("app:tags-list")
