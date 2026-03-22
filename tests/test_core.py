import os
import sys
import tempfile
import unittest

# Agregar taskmanager/core al path para poder importar los módulos
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
CORE_DIR = os.path.join(PROJECT_ROOT, "taskmanager", "core")

if CORE_DIR not in sys.path:
    sys.path.insert(0, CORE_DIR)

import storage
import users
import tasks


class TestCoreFunctions(unittest.TestCase):
    def setUp(self):
        # Guardar rutas originales
        self.original_users_file = storage.USERS_FILE
        self.original_tasks_file = storage.TASKS_FILE

        # Crear archivos temporales para no tocar tus txt reales
        self.temp_dir = tempfile.TemporaryDirectory()
        storage.USERS_FILE = os.path.join(self.temp_dir.name, "users.txt")
        storage.TASKS_FILE = os.path.join(self.temp_dir.name, "tasks.txt")

        # Inicializar archivos vacíos
        storage.initialize_files()

        # Reiniciar listas en memoria
        users.users = []
        tasks.tasks = []

    def tearDown(self):
        # Restaurar rutas originales
        storage.USERS_FILE = self.original_users_file
        storage.TASKS_FILE = self.original_tasks_file
        self.temp_dir.cleanup()

    def test_register_user(self):
        user = users.register_user("Ana", "ana@mail.com", "administrator")

        self.assertEqual(user["id"], 1)
        self.assertEqual(user["name"], "Ana")
        self.assertEqual(user["email"], "ana@mail.com")
        self.assertEqual(user["role"], "administrator")
        self.assertEqual(len(users.list_users()), 1)

    def test_create_task(self):
        task = tasks.create_task("Tarea 1", "Descripción de prueba")

        self.assertEqual(task["id"], 1)
        self.assertEqual(task["title"], "Tarea 1")
        self.assertEqual(task["description"], "Descripción de prueba")
        self.assertEqual(task["state"], "pending")
        self.assertIsNone(task["assigned_to"])
        self.assertEqual(len(tasks.list_tasks()), 1)

    def test_assign_task(self):
        new_task = tasks.create_task("Tarea 2", "Asignar usuario")
        updated_task = tasks.assign_task(new_task["id"], 5)

        self.assertIsNotNone(updated_task)
        self.assertEqual(updated_task["assigned_to"], 5)
        self.assertEqual(tasks.list_tasks()[0]["assigned_to"], 5)

    def test_update_state_task(self):
        new_task = tasks.create_task("Tarea 3", "Cambiar estado")
        tasks.update_state_task(new_task["id"], "completed")

        self.assertEqual(tasks.list_tasks()[0]["state"], "completed")


if __name__ == "__main__":
    unittest.main()