from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField()

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class TaskForm(forms.Form):
    title = forms.CharField(max_length=150, label="Título")
    description = forms.CharField(widget=forms.Textarea, label="Descripción")
    status = forms.ChoiceField(
        choices=[
            ("pending", "Pendiente"),
            ("in_progress", "En progreso"),
            ("completed", "Completada"),
        ],
        initial="pending",
        label="Estado",
    )


class AssignTaskForm(forms.Form):
    task_id = forms.IntegerField(label="ID de la tarea")
    user_id = forms.IntegerField(label="ID del usuario")