# Modelo entidad-relación

Diagrama entidad-relación del sistema para representar usuarios, proyectos y tareas en la base de datos.

```mermaid
erDiagram
    USER ||--o{ TASK : asigna
    PROJECT ||--o{ TASK : contiene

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
    }

    TASK {
        int id
        string title
        string description
        string status
        int assigned_to
        int project_id
    }