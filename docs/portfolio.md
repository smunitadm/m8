# Portfolio del proyecto: Gestor de Tareas Colaborativo

## Descripción general

Gestor de Tareas Colaborativo es una aplicación web desarrollada con Django para administrar proyectos y tareas dentro de un equipo de trabajo. El sistema permite registrar usuarios, autenticarlos, definir roles, crear proyectos, asignar tareas y hacer seguimiento del estado de avance.

El objetivo principal del proyecto fue aplicar conceptos de desarrollo backend con Django, integración de formularios, relaciones entre modelos, vistas protegidas con autenticación y operaciones CRUD utilizando el ORM.


## Tecnologías utilizadas

- Python 3
- Django
- SQLite para desarrollo
- Django ORM
- HTML5
- CSS3
- Bootstrap 5
- JavaScript
- Git y GitHub


## Capturas de pantalla del sistema

### Inicio
![Inicio](img/home.png)

### Inicio de sesión
![Login](img/login.png)

### Registro
![Registro](img/register.png)

### Listado de tareas
![Listado de tareas](img/task-list.png)

### Formulario de tarea
![Formulario de tarea 1](img/task-form1.png)
![Formulario de tarea 1](img/task-form2.png)

## Resultados y métricas alcanzadas

Durante el desarrollo del proyecto se logró implementar:

- Registro de usuarios con Django Authentication.
- Inicio y cierre de sesión con control de acceso.
- Definición de roles base: administrador y colaborador.
- Modelo de proyectos con colaboradores asociados.
- CRUD completo de tareas con Django ORM.
- Formularios integrados con validación de Django.
- Vistas protegidas para usuarios autenticados.
- Interfaz web simple y funcional con Bootstrap.

### Métricas del proyecto

- 3 modelos principales del dominio: perfil de usuario, proyecto y tarea.
- 4 operaciones CRUD implementadas para tareas: crear, listar, editar y eliminar.
- 2 roles base definidos para el sistema.
- 5 vistas funcionales principales para la gestión del flujo.
- 1 sistema de autenticación integrado con registro y login.