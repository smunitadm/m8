from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

# Importamos UserProfile porque de ahí sacaremos los roles
from .models import Project, Task, UserProfile


class RegisterForm(UserCreationForm):
    # Campo extra para pedir correo en el registro
    email = forms.EmailField(label="Correo electrónico")

    # Campo extra para que el usuario elija su rol al registrarse
    role = forms.ChoiceField(
        choices=UserProfile.ROLE_CHOICES,  # Usa las opciones definidas en el modelo
        label="Rol",
        initial=UserProfile.ROLE_COLLABORATOR,  # Deja "colaborador" por defecto
    )

    class Meta:
        model = User
        # Agregamos "role" al formulario, aunque no pertenece al modelo User,
        # porque lo capturaremos manualmente en la vista
        fields = ["username", "email", "role", "password1", "password2"]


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
    # Personalizamos el campo de fecha para que salga como selector de fecha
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
        # Sacamos "user" de kwargs para filtrar proyectos y usuarios según quien inició sesión
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)

        # Estos campos no serán obligatorios
        self.fields["assigned_to"].required = False
        self.fields["description"].required = False

        if user is not None:
            # Solo mostramos proyectos donde el usuario participa como colaborador
            user_projects = Project.objects.filter(collaborators=user).distinct()
            self.fields["project"].queryset = user_projects

            # Solo mostramos usuarios que pertenecen a esos mismos proyectos
            self.fields["assigned_to"].queryset = User.objects.filter(
                projects__in=user_projects
            ).distinct().order_by("username")
        else:
            # Si no hay usuario, no mostramos nada para evitar errores o accesos raros
            self.fields["project"].queryset = Project.objects.none()
            self.fields["assigned_to"].queryset = User.objects.none()


class AssignTaskForm(forms.Form):
    # Este formulario se usa solo para asignar una tarea a un usuario
    assigned_to = forms.ModelChoiceField(
        queryset=User.objects.none(),
        label="Usuario asignado",
        required=False,
    )

    def __init__(self, *args, **kwargs):
        # Recibimos el proyecto para limitar la asignación a sus colaboradores
        project = kwargs.pop("project", None)
        super().__init__(*args, **kwargs)

        if project is not None:
            # Solo se podrá asignar la tarea a usuarios que pertenezcan a ese proyecto
            self.fields["assigned_to"].queryset = project.collaborators.all().order_by("username")