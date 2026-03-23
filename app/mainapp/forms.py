from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Project, Task, UserProfile


class RegisterForm(UserCreationForm):
    # Campo extra para pedir correo
    email = forms.EmailField(label="Correo electrónico")

    # Campo extra para elegir rol al registrarse
    role = forms.ChoiceField(
        choices=UserProfile.ROLE_CHOICES,
        label="Rol",
        initial=UserProfile.ROLE_COLLABORATOR,
    )

    class Meta:
        model = User
        # "role" se muestra en el formulario, pero se procesa en la vista
        fields = ["username", "email", "role", "password1", "password2"]


class UserUpdateForm(forms.ModelForm):
    # Formulario para editar usuario desde el sistema
    email = forms.EmailField(label="Correo electrónico")
    role = forms.ChoiceField(
        choices=UserProfile.ROLE_CHOICES,
        label="Rol",
    )

    class Meta:
        model = User
        fields = ["username", "email"]


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ["name", "description", "collaborators"]
        labels = {
            "name": "Nombre",
            "description": "Descripción",
            "collaborators": "Colaboradores",
        }
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "collaborators": forms.SelectMultiple(attrs={"class": "form-select"}),
        }


class TaskForm(forms.ModelForm):
    # Selector de fecha para la fecha límite
    due_date = forms.DateField(
        required=False,
        label="Fecha límite",
        widget=forms.DateInput(attrs={"type": "date"}),
    )

    class Meta:
        model = Task

        # Aquí quitamos assigned_to para que la asignación
        # se haga aparte con AssignTaskForm
        fields = ["title", "description", "status", "project", "due_date"]

        labels = {
            "title": "Título",
            "description": "Descripción",
            "status": "Estado",
            "project": "Proyecto",
        }

        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "project": forms.Select(attrs={"class": "form-select"}),
        }

    def __init__(self, *args, **kwargs):
        # Recibimos el usuario para filtrar proyectos
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

        self.fields["description"].required = False

        if user is not None:
            user_projects = Project.objects.filter(collaborators=user).distinct()
            self.fields["project"].queryset = user_projects
        else:
            self.fields["project"].queryset = Project.objects.none()


class AssignTaskForm(forms.Form):
    # Formulario separado para asignar tareas
    assigned_to = forms.ModelChoiceField(
        queryset=User.objects.none(),
        label="Usuario asignado",
        required=False,
    )

    def __init__(self, *args, **kwargs):
        # Recibimos el proyecto para limitar usuarios asignables
        project = kwargs.pop("project", None)
        super().__init__(*args, **kwargs)

        if project is not None:
            self.fields["assigned_to"].queryset = (
                project.collaborators.all().order_by("username")
            )