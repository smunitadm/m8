# Modelo entidad-relación

Diagrama entidad-relación del sistema para representar usuarios, proyectos, colaboradores y tareas en la base de datos.

```mermaid
erDiagram
    USER ||--o{ PROJECT : owns
    USER ||--o{ TASK : creates
    USER ||--o{ TASK : is_assigned_to
    PROJECT ||--o{ TASK : contains
    PROJECT ||--o{ PROJECT_COLLABORATOR : has
    USER ||--o{ PROJECT_COLLABORATOR : collaborates

    USER {
        int id
        string username
        string email
        string role
    }

    PROJECT {
        int id
        string name
        string description
        int owner_id
        datetime created_at
        datetime updated_at
    }

    PROJECT_COLLABORATOR {
        int id
        int project_id
        int user_id
    }

    TASK {
        int id
        string title
        string description
        string status
        int project_id
        int created_by
        int assigned_to
        date due_date
        datetime created_at
        datetime updated_at
    }