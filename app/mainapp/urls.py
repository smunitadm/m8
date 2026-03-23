from django.contrib.auth import views as auth_views
from django.urls import path

from .views import (
    home_view,
    project_create_view,
    register_view,
    task_assign_view,
    task_create_view,
    task_delete_view,
    task_list_view,
    task_update_view,
    user_delete_view,
    user_list_view,
    user_update_view,
)

urlpatterns = [
    path("", home_view, name="home"),
    path("register/", register_view, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    path("projects/create/", project_create_view, name="project_create"),

    path("tasks/", task_list_view, name="task_list"),
    path("tasks/create/", task_create_view, name="task_create"),
    path("tasks/<int:pk>/edit/", task_update_view, name="task_update"),
    path("tasks/<int:pk>/delete/", task_delete_view, name="task_delete"),
    path("tasks/<int:pk>/assign/", task_assign_view, name="task_assign"),

    path("users/", user_list_view, name="user_list"),
    path("users/<int:pk>/edit/", user_update_view, name="user_update"),
    path("users/<int:pk>/delete/", user_delete_view, name="user_delete"),
]