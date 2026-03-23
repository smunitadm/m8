// Esperar a que todo el contenido HTML cargue antes de ejecutar el script
document.addEventListener("DOMContentLoaded", () => {
    // Buscar formularios
    const registerForm = document.querySelector("#register-form");
    const loginForm = document.querySelector("#login-form");

    // Si se trata del formulario de registro, agregar validación al enviarlo
    if (registerForm) {
        registerForm.addEventListener("submit", (event) => {
            // Capturar los campos reales que Django genera por defecto
            const username = document.querySelector("#id_username");
            const email = document.querySelector("#id_email");
            const password = document.querySelector("#id_password1");
            const confirm = document.querySelector("#id_password2");
            const message = document.querySelector("#register-message");

            // Arreglo para mensajes de error
            let errors = [];

            // Validar que no haya campos vacíos (y que no sean espacios en blanco)
            if (!username.value.trim()) {
                errors.push("El nombre de usuario es obligatorio.");
            }

            if (!email.value.trim()) {
                errors.push("El correo electrónico es obligatorio.");
            }

            if (!password.value.trim()) {
                errors.push("La contraseña es obligatoria.");
            }

            // Validar que la contraseña tenga al menos 8 caracteres
            if (password.value && password.value.length < 8) {
                errors.push("La contraseña debe tener al menos 8 caracteres.");
            }

            // Validar que ambas contraseñas coincidan
            if (password.value !== confirm.value) {
                errors.push("Las contraseñas no coinciden.");
            }

            // Si hay errores, mostrarlos en pantalla y bloquear el envío
            if (errors.length > 0) {
                event.preventDefault();
                message.className = "alert alert-danger mb-3";
                message.innerHTML = errors.join("<br>");
            } else {
                // Si no hay errores, mostrar mensaje visual
                // y permitir que el formulario se envíe normalmente
                message.className = "alert alert-success mb-3";
                message.textContent = "Validación correcta.";
            }
        });
    }

    // Si se trata del formulario para iniciar sesión, agregar validación al enviarlo
    if (loginForm) {
        loginForm.addEventListener("submit", (event) => {
            // Capturar los campos reales del formulario de login en Django
            const username = document.querySelector("#id_username");
            const password = document.querySelector("#id_password");
            const message = document.querySelector("#login-message");

            // Arreglo para mensajes de error
            let errors = [];

            // Validar que no haya campos vacíos (y que no sean espacios en blanco)
            if (!username.value.trim()) {
                errors.push("El nombre de usuario es obligatorio.");
            }

            if (!password.value.trim()) {
                errors.push("La contraseña es obligatoria.");
            }

            // Si hay errores, mostrarlos en pantalla y bloquear el envío
            if (errors.length > 0) {
                event.preventDefault();
                message.className = "alert alert-danger mb-3";
                message.innerHTML = errors.join("<br>");
            } else {
                // Si no hay errores, mostrar mensaje visual
                // y permitir que el formulario se envíe normalmente
                message.className = "alert alert-success mb-3";
                message.textContent = "Validación correcta.";
            }
        });
    }
});