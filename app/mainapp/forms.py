from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Project, Task


class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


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
    due_date = forms.DateField(
        required=False,
        label="Fecha límite",
        widget=forms.DateInput(attrs={"type": "date"}),
    )

    class Meta:
        model = Task
        fields = ["title", "description", "status", "project", "assigned_to", "due_date"]
        labels = {
            "title": "Título",
            "description": "Descripción",
            "status": "Estado",
            "project": "Proyecto",
            "assigned_to": "Asignar a",
        }
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "status": forms.Select(attrs={"class": "form-select"}),
            "project": forms.Select(attrs={"class": "form-select"}),
            "assigned_to": forms.Select(attrs={"class": "form-select"}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

        self.fields["assigned_to"].required = False
        self.fields["description"].required = False

        if user is not None:
            user_projects = Project.objects.filter(collaborators=user).distinct()
            self.fields["project"].queryset = user_projects
            self.fields["assigned_to"].queryset = User.objects.filter(
                projects__in=user_projects
            ).distinct().order_by("username")
        else:
            self.fields["project"].queryset = Project.objects.none()
            self.fields["assigned_to"].queryset = User.objects.none()


class AssignTaskForm(forms.Form):
    assigned_to = forms.ModelChoiceField(
        queryset=User.objects.none(),
        label="Usuario asignado",
        required=False,
    )

    def __init__(self, *args, **kwargs):
        project = kwargs.pop("project", None)
        super().__init__(*args, **kwargs)

        if project is not None:
            self.fields["assigned_to"].queryset = project.collaborators.all().order_by("username")