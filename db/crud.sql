-- CREATE

INSERT INTO users (username, email, role)
VALUES ('sole', 'sole@mail.com', 'admin');

INSERT INTO users (username, email, role)
VALUES ('colab1', 'colab1@mail.com', 'collaborator');

INSERT INTO projects (name, description, owner_id)
VALUES ('Proyecto inicial', 'Proyecto base del sistema', 1);

INSERT INTO project_collaborators (project_id, user_id)
VALUES (1, 2);

INSERT INTO tasks (title, description, status, project_id, created_by, assigned_to, due_date)
VALUES (
    'Primera tarea',
    'Descripción de prueba',
    'pending',
    1,
    1,
    2,
    '2026-03-30'
);

-- READ

SELECT * FROM users;
SELECT * FROM projects;
SELECT * FROM project_collaborators;
SELECT * FROM tasks;
SELECT * FROM tasks WHERE assigned_to = 2;
SELECT * FROM tasks WHERE project_id = 1;

-- UPDATE

UPDATE tasks
SET status = 'completed'
WHERE id = 1;

UPDATE users
SET role = 'collaborator'
WHERE id = 1;

UPDATE projects
SET description = 'Proyecto base actualizado'
WHERE id = 1;

-- DELETE

DELETE FROM tasks
WHERE id = 1;

DELETE FROM project_collaborators
WHERE project_id = 1 AND user_id = 2;

DELETE FROM projects
WHERE id = 1;

DELETE FROM users
WHERE id IN (1, 2);