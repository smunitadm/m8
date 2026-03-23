-- CREATE
INSERT INTO users (username, email, role) VALUES ('sole', 'sole@mail.com', 'administrador');
INSERT INTO projects (name, description) VALUES ('Proyecto inicial', 'Proyecto base del sistema');
INSERT INTO tasks (title, description, status, assigned_to, project_id)
VALUES ('Primera tarea', 'Descripción de prueba', 'pending', 1, 1);

-- READ
SELECT * FROM users;
SELECT * FROM tasks;
SELECT * FROM tasks WHERE assigned_to = 1;

-- UPDATE
UPDATE tasks SET status = 'completed' WHERE id = 1;
UPDATE users SET role = 'colaborador' WHERE id = 1;

-- DELETE
DELETE FROM tasks WHERE id = 1;
DELETE FROM users WHERE id = 1;