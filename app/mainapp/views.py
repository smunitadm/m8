from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group, User
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from .forms import (
    AssignTaskForm,
    ProjectForm,
    RegisterForm,
    TaskForm,
    UserUpdateForm,
)
from .models import Project, Task, UserProfile


def home_view(request):
    return render(request, "index.html")


def is_admin(user):
    """
    Devuelve True si el usuario pertenece al grupo Administrador.
    """
    return user.is_authenticated and user.groups.filter(name="Administrador").exists()


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            # Guardamos el usuario base de Django
            user = form.save()

            # Leemos el rol elegido en el formulario
            role = form.cleaned_data["role"]

            # Traducimos el rol a grupo Django
            if role == UserProfile.ROLE_ADMIN:
                group_name = "Administrador"
            else:
                group_name = "Colaborador"

            # Asignamos grupo
            group = Group.objects.get(name=group_name)
            user.groups.add(group)

            # Guardamos también el rol en el perfil
            profile, created = UserProfile.objects.get_or_create(user=user)
            profile.role = role
            profile.save()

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

            # El creador queda como dueño del proyecto
            project.owner = request.user
            project.save()
            form.save_m2m()

            # Y también queda agregado como colaborador
            project.collaborators.add(request.user)

            return redirect("task_list")
    else:
        form = ProjectForm()

    return render(request, "project_form.html", {"form": form, "title": "Crear proyecto"})


@login_required
def task_list_view(request):
    # Solo muestra tareas de proyectos donde participa el usuario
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
        "is_admin": is_admin(request.user),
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
    # Solo los administradores pueden asignar tareas
    if not is_admin(request.user):
        raise PermissionDenied("Solo los administradores pueden asignar tareas.")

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


@login_required
def user_list_view(request):
    # Solo admin puede gestionar usuarios
    if not is_admin(request.user):
        raise PermissionDenied("Solo los administradores pueden gestionar usuarios.")

    users = User.objects.select_related("profile").all().order_by("username")

    return render(request, "user_list.html", {"users": users})


@login_required
def user_update_view(request, pk):
    # Solo admin puede editar usuarios
    if not is_admin(request.user):
        raise PermissionDenied("Solo los administradores pueden gestionar usuarios.")

    user_obj = get_object_or_404(User, pk=pk)

    # Cargamos el rol actual al abrir el formulario
    initial = {"role": user_obj.profile.role}

    if request.method == "POST":
        form = UserUpdateForm(request.POST, instance=user_obj)
        if form.is_valid():
            updated_user = form.save()
            role = form.cleaned_data["role"]

            # Limpiamos grupos anteriores
            updated_user.groups.clear()

            # Reasignamos según el rol elegido
            if role == UserProfile.ROLE_ADMIN:
                group_name = "Administrador"
            else:
                group_name = "Colaborador"

            group = Group.objects.get(name=group_name)
            updated_user.groups.add(group)

            # Actualizamos el perfil
            updated_user.profile.role = role
            updated_user.profile.save()

            return redirect("user_list")
    else:
        form = UserUpdateForm(instance=user_obj, initial=initial)

    return render(request, "user_form.html", {"form": form, "title": "Editar usuario"})


@login_required
def user_delete_view(request, pk):
    # Solo admin puede eliminar usuarios
    if not is_admin(request.user):
        raise PermissionDenied("Solo los administradores pueden gestionar usuarios.")

    user_obj = get_object_or_404(User, pk=pk)

    # Evita que el admin se elimine a sí mismo
    if request.user == user_obj:
        raise PermissionDenied("No puedes eliminar tu propio usuario.")

    if request.method == "POST":
        user_obj.delete()
        return redirect("user_list")

    return render(request, "user_confirm_delete.html", {"user_obj": user_obj})