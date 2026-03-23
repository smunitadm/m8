from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import AssignTaskForm, ProjectForm, RegisterForm, TaskForm
from .models import Project, Task


def home_view(request):
    return render(request, "index.html")


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "register.html", {"form": form})


@login_required
def project_create_view(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            form.save_m2m()
            project.collaborators.add(request.user)
            return redirect("task_list")
    else:
        form = ProjectForm()

    return render(request, "project_form.html", {"form": form, "title": "Crear proyecto"})


@login_required
def task_list_view(request):
    tasks = Task.objects.select_related("project", "assigned_to", "created_by").filter(
        project__collaborators=request.user
    ).distinct()

    status = request.GET.get("status", "").strip()
    if status:
        tasks = tasks.filter(status=status)

    context = {
        "tasks": tasks,
        "status": status,
        "status_choices": Task.STATUS_CHOICES,
    }
    return render(request, "task_list.html", context)


@login_required
def task_create_view(request):
    if not Project.objects.filter(collaborators=request.user).exists():
        return redirect("project_create")

    if request.method == "POST":
        form = TaskForm(request.POST, user=request.user)
        if form.is_valid():
            task = form.save(commit=False)
            task.created_by = request.user
            task.save()
            return redirect("task_list")
    else:
        form = TaskForm(user=request.user)

    return render(request, "task_form.html", {"form": form, "title": "Crear tarea"})


@login_required
def task_update_view(request, pk):
    task = get_object_or_404(Task, pk=pk, project__collaborators=request.user)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task, user=request.user)
        if form.is_valid():
            form.save()
            return redirect("task_list")
    else:
        form = TaskForm(instance=task, user=request.user)

    return render(request, "task_form.html", {"form": form, "title": "Editar tarea"})


@login_required
def task_delete_view(request, pk):
    task = get_object_or_404(Task, pk=pk, project__collaborators=request.user)

    if request.method == "POST":
        task.delete()
        return redirect("task_list")

    return render(request, "task_confirm_delete.html", {"task": task})


@login_required
def task_assign_view(request, pk):
    task = get_object_or_404(Task, pk=pk, project__collaborators=request.user)

    if request.method == "POST":
        form = AssignTaskForm(request.POST, project=task.project)
        if form.is_valid():
            task.assigned_to = form.cleaned_data["assigned_to"]
            task.save()
            return redirect("task_list")
    else:
        form = AssignTaskForm(
            initial={"assigned_to": task.assigned_to},
            project=task.project,
        )

    return render(
        request,
        "task_form.html",
        {"form": form, "title": f"Asignar tarea: {task.title}"},
    )