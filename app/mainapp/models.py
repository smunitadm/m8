from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    ROLE_ADMIN = "admin"
    ROLE_COLLABORATOR = "collaborator"

    ROLE_CHOICES = [
        (ROLE_ADMIN, "Administrador"),
        (ROLE_COLLABORATOR, "Colaborador"),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=ROLE_COLLABORATOR,
    )

    def __str__(self):
        return f"{self.user.username} - {self.get_role_display()}"