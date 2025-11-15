from django.shortcuts import render, redirect
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from .models import *
from .forms import *
from django.contrib import messages
from django.http import HttpResponseNotFound
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
# Create your views here.
def home_view(request):
    return render(request, "home.html", {'caller' : 'home'})


class TaskList(LoginRequiredMixin, ListView):
    model = Task
    context_object_name = "tasks"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tasks'] = context["tasks"].filter(user = self.request.user)
        return context


class TaskDetail(LoginRequiredMixin,DetailView):
    model = Task
    context_object_name = "task"
    template_name = "todo/detail.html"

    def get_queryset(self):
        base_qs = super(TaskDetail, self).get_queryset()
        return base_qs.filter(user = self.request.user)



@login_required(login_url= "account_login")
def create_task_view(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = Task(title = form.cleaned_data["title"], description = form.cleaned_data["description"],
                        is_completed = form.cleaned_data["is_completed"], user = request.user)
            task.save()
            messages.success(request, "Your task is successfully created!")
            return redirect("tasks")
    else:
        form = TaskForm()
    return render(request, "todo/create_task.html", {"form" : form, "caller" : "create_task"})




@login_required(login_url= "account_login")
def edit_task_view(request, id):
    try:
        task = Task.objects.get(id = id, user = request.user)
    except:
        return HttpResponseNotFound("Task is not found")
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task.title = form.cleaned_data["title"]
            task.description = form.cleaned_data["description"]
            task.is_completed = form.cleaned_data["is_completed"]
            task.save()
            messages.success(request, "Task editing is completed")
            return redirect("tasks")
    else:
        form = TaskForm(initial= {
            "title" : task.title,
            "description" : task.description,
            "is_completed" : task.is_completed
        })
    return render(request, "todo/create_task.html", {'form' : form, "caller" : "edit_task"})





@login_required(login_url= "account_login")
def delete_task_view(request, id):
    try:
        task = Task.objects.get(id = id, user = request.user)
    except:
        return HttpResponseNotFound("Task is not found")
    if request.method == "POST":
        task.delete()
        messages.success(request, "Task was deleted")
        return redirect("tasks")
    else:

        return render(request, "todo/task_delete.html", {"task" : task})
    

@login_required(login_url= "account_login")
def edit_profile(request):
    user = request.user
    profile = request.user.profile
    if request.method == "GET":
        form = ProfileForm(initial= {
            "username" : user.username,
            "name" : user.first_name,
            "last_name" : user.last_name,
            "avatar" : profile.avatar,
            "email" : user.email
        })
        return render(request, 'todo/profile.html', {'form' : form, "user" : user})
    else:
        form = ProfileForm(request.POST, request.FILES)
        if form.is_valid():
            user.username = form.cleaned_data["username"]
            user.first_name = form.cleaned_data["name"]
            user.last_name = form.cleaned_data["last_name"]
            user.save()
            profile.avatar = form.cleaned_data["avatar"]
            profile.save()

            messages.success(request, "Profile Updated")
            return redirect("home")
        else:
            return render(request, 'todo/profile.html', {'form' : form, "user" : user})