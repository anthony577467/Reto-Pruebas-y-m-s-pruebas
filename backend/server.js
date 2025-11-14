const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');
const sqlite3 = require('sqlite3').verbose();
const path = require('path');

const app = express();
const PORT = 3000;

// Middleware
app.use(cors());
app.use(bodyParser.json());
app.use(bodyParser.urlencoded({ extended: true }));

// Servir archivos estáticos del frontend
app.use(express.static(path.join(__dirname, '../frontend')));

// Base de datos SQLite
const db = new sqlite3.Database(':memory:');

// Crear tabla de estudiantes
db.serialize(() => {
  db.run(`
    CREATE TABLE estudiantes (
      id INTEGER PRIMARY KEY AUTOINCREMENT,
      nombre TEXT NOT NULL,
      email TEXT NOT NULL,
      edad INTEGER,
      carrera TEXT,
      fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP
    )
  `);

  // Insertar datos de ejemplo
  const stmt = db.prepare("INSERT INTO estudiantes (nombre, email, edad, carrera) VALUES (?, ?, ?, ?)");
  stmt.run("Juan Pérez", "juan@example.com", 20, "Ingeniería de Sistemas");
  stmt.run("María García", "maria@example.com", 22, "Administración");
  stmt.run("Carlos López", "carlos@example.com", 21, "Contaduría");
  stmt.finalize();
});

// === RUTAS API ===

// Obtener todos los estudiantes
app.get('/api/estudiantes', (req, res) => {
  db.all("SELECT * FROM estudiantes", [], (err, rows) => {
    if (err) {
      res.status(500).json({ error: err.message });
      return;
    }
    res.json({ estudiantes: rows });
  });
});

// Obtener estudiante por ID
app.get('/api/estudiantes/:id', (req, res) => {
  const id = req.params.id;
  db.get("SELECT * FROM estudiantes WHERE id = ?", [id], (err, row) => {
    if (err) {
      res.status(500).json({ error: err.message });
      return;
    }
    if (!row) {
      res.status(404).json({ error: "Estudiante no encontrado" });
      return;
    }
    res.json({ estudiante: row });
  });
});

// Crear nuevo estudiante (VULNERABILIDAD: Sin validación adecuada)
app.post('/api/estudiantes', (req, res) => {
  const { nombre, email, edad, carrera } = req.body;
  
  // VULNERABILIDAD: SQL Injection potencial (para demostración)
  // En producción NUNCA usar concatenación directa
  const query = `INSERT INTO estudiantes (nombre, email, edad, carrera) VALUES ('${nombre}', '${email}', ${edad}, '${carrera}')`;
  
  db.run(query, function(err) {
    if (err) {
      res.status(500).json({ error: err.message });
      return;
    }
    res.json({
      message: "Estudiante creado exitosamente",
      id: this.lastID
    });
  });
});

// Actualizar estudiante
app.put('/api/estudiantes/:id', (req, res) => {
  const { nombre, email, edad, carrera } = req.body;
  const id = req.params.id;
  
  db.run(
    "UPDATE estudiantes SET nombre = ?, email = ?, edad = ?, carrera = ? WHERE id = ?",
    [nombre, email, edad, carrera, id],
    function(err) {
      if (err) {
        res.status(500).json({ error: err.message });
        return;
      }
      res.json({ message: "Estudiante actualizado", changes: this.changes });
    }
  );
});

// Eliminar estudiante
app.delete('/api/estudiantes/:id', (req, res) => {
  const id = req.params.id;
  
  db.run("DELETE FROM estudiantes WHERE id = ?", [id], function(err) {
    if (err) {
      res.status(500).json({ error: err.message });
      return;
    }
    res.json({ message: "Estudiante eliminado", changes: this.changes });
  });
});

// Ruta de búsqueda (VULNERABILIDAD: XSS potencial)
app.get('/api/buscar', (req, res) => {
  const query = req.query.q;
  
  // Sin sanitización de entrada
  db.all(`SELECT * FROM estudiantes WHERE nombre LIKE '%${query}%'`, [], (err, rows) => {
    if (err) {
      res.status(500).json({ error: err.message });
      return;
    }
    res.json({ resultados: rows, query: query });
  });
});

// Ruta de login (VULNERABILIDAD: Sin autenticación real)
app.post('/api/login', (req, res) => {
  const { username, password } = req.body;
  
  // VULNERABILIDAD: Credenciales hardcodeadas
  if (username === 'admin' && password === 'admin123') {
    res.json({ 
      success: true, 
      token: "fake-jwt-token-12345",
      message: "Login exitoso" 
    });
  } else {
    res.status(401).json({ success: false, message: "Credenciales inválidas" });
  }
});

// Iniciar servidor
app.listen(PORT, () => {
  console.log(`🚀 Servidor corriendo en http://localhost:${PORT}`);
  console.log(`📊 API disponible en http://localhost:${PORT}/api/estudiantes`);
});

// Cerrar base de datos al terminar
process.on('SIGINT', () => {
  db.close();
  process.exit();
});
