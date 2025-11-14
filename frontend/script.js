const API_URL = 'http://localhost:3000/api';

// Referencias a elementos del DOM
const loginSection = document.getElementById('login-section');
const mainContent = document.getElementById('main-content');
const loginForm = document.getElementById('login-form');
const loginMessage = document.getElementById('login-message');
const estudianteForm = document.getElementById('estudiante-form');
const formMessage = document.getElementById('form-message');
const estudiantesList = document.getElementById('estudiantes-list');
const refreshBtn = document.getElementById('refresh-btn');
const searchBtn = document.getElementById('search-btn');
const searchInput = document.getElementById('search-input');
const searchResults = document.getElementById('search-results');

// === LOGIN ===
loginForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    
    try {
        const response = await fetch(`${API_URL}/login`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ username, password })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showMessage(loginMessage, data.message, 'success');
            setTimeout(() => {
                loginSection.style.display = 'none';
                mainContent.style.display = 'block';
                cargarEstudiantes();
            }, 1000);
        } else {
            showMessage(loginMessage, data.message, 'error');
        }
    } catch (error) {
        showMessage(loginMessage, 'Error de conexión con el servidor', 'error');
    }
});

// === REGISTRAR ESTUDIANTE ===
estudianteForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const formData = {
        nombre: document.getElementById('nombre').value,
        email: document.getElementById('email').value,
        edad: document.getElementById('edad').value,
        carrera: document.getElementById('carrera').value
    };
    
    try {
        const response = await fetch(`${API_URL}/estudiantes`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(formData)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            showMessage(formMessage, '✅ ' + data.message, 'success');
            estudianteForm.reset();
            cargarEstudiantes();
        } else {
            showMessage(formMessage, '❌ Error: ' + data.error, 'error');
        }
    } catch (error) {
        showMessage(formMessage, '❌ Error de conexión: ' + error.message, 'error');
    }
});

// === CARGAR ESTUDIANTES ===
async function cargarEstudiantes() {
    estudiantesList.innerHTML = '<div class="loading">Cargando estudiantes...</div>';
    
    try {
        const response = await fetch(`${API_URL}/estudiantes`);
        const data = await response.json();
        
        if (data.estudiantes && data.estudiantes.length > 0) {
            mostrarEstudiantes(data.estudiantes, estudiantesList);
        } else {
            estudiantesList.innerHTML = '<p>No hay estudiantes registrados.</p>';
        }
    } catch (error) {
        estudiantesList.innerHTML = '<p class="error">Error al cargar estudiantes: ' + error.message + '</p>';
    }
}

// === MOSTRAR ESTUDIANTES ===
function mostrarEstudiantes(estudiantes, contenedor) {
    contenedor.innerHTML = '';
    
    estudiantes.forEach(est => {
        const div = document.createElement('div');
        div.className = 'estudiante-item';
        div.innerHTML = `
            <div class="estudiante-header">
                <span class="estudiante-nombre">${est.nombre}</span>
                <button class="btn btn-danger" onclick="eliminarEstudiante(${est.id})">🗑️ Eliminar</button>
            </div>
            <div class="estudiante-info">
                <div class="info-item"><strong>📧 Email:</strong> ${est.email}</div>
                <div class="info-item"><strong>🎂 Edad:</strong> ${est.edad} años</div>
                <div class="info-item"><strong>🎓 Carrera:</strong> ${est.carrera}</div>
                <div class="info-item"><strong>📅 Registro:</strong> ${new Date(est.fecha_registro).toLocaleDateString()}</div>
            </div>
        `;
        contenedor.appendChild(div);
    });
}

// === ELIMINAR ESTUDIANTE ===
async function eliminarEstudiante(id) {
    if (!confirm('¿Estás seguro de eliminar este estudiante?')) {
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/estudiantes/${id}`, {
            method: 'DELETE'
        });
        
        const data = await response.json();
        
        if (response.ok) {
            alert('✅ ' + data.message);
            cargarEstudiantes();
        } else {
            alert('❌ Error: ' + data.error);
        }
    } catch (error) {
        alert('❌ Error: ' + error.message);
    }
}

// === BUSCAR ESTUDIANTES ===
searchBtn.addEventListener('click', async () => {
    const query = searchInput.value.trim();
    
    if (!query) {
        alert('Por favor ingresa un término de búsqueda');
        return;
    }
    
    searchResults.innerHTML = '<div class="loading">Buscando...</div>';
    
    try {
        const response = await fetch(`${API_URL}/buscar?q=${encodeURIComponent(query)}`);
        const data = await response.json();
        
        if (data.resultados && data.resultados.length > 0) {
            searchResults.innerHTML = `<h3>Resultados para: "${data.query}"</h3>`;
            mostrarEstudiantes(data.resultados, searchResults);
        } else {
            searchResults.innerHTML = '<p>No se encontraron resultados.</p>';
        }
    } catch (error) {
        searchResults.innerHTML = '<p class="error">Error en la búsqueda: ' + error.message + '</p>';
    }
});

// === REFRESCAR LISTA ===
refreshBtn.addEventListener('click', cargarEstudiantes);

// === UTILIDAD PARA MOSTRAR MENSAJES ===
function showMessage(element, message, type) {
    element.textContent = message;
    element.className = `message ${type}`;
    element.style.display = 'block';
    
    setTimeout(() => {
        element.style.display = 'none';
    }, 5000);
}

// Permitir búsqueda con Enter
searchInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        searchBtn.click();
    }
});
