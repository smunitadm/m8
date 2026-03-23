from django.contrib.auth.models import Group, User
from django.db.models.signals import post_migrate, post_save
from django.dispatch import receiver

from .models import UserProfile


@receiver(post_migrate)
def create_default_groups(sender, **kwargs):
    if sender.name != "mainapp":
        return

    Group.objects.get_or_create(name="Administrador")
    Group.objects.get_or_create(name="Colaborador")


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)