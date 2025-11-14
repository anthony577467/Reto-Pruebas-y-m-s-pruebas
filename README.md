# Proyecto de Pruebas de Software - Sistema de Gestión de Estudiantes

## 📋 Descripción del Proyecto

Este proyecto simula un sistema web de gestión de estudiantes que incluye:
- **Frontend**: Interfaz web con formularios y validaciones
- **Backend**: API REST con Node.js y Express
- **Pruebas Funcionales**: Automatización con Selenium y Playwright
- **Pruebas de Seguridad**: Análisis con OWASP ZAP / Burp Suite

## 🏗️ Estructura del Proyecto

```
reto_pruebas/
├── backend/          # API REST (Node.js + Express)
├── frontend/         # Interfaz web (HTML, CSS, JS)
├── tests/           # Pruebas automatizadas
│   ├── selenium/    # Scripts con Selenium
│   └── playwright/  # Scripts con Playwright
├── docs/            # Documentación y reportes
└── security/        # Reportes de seguridad
```

## 🚀 Instalación y Configuración

### Prerrequisitos
- Node.js (v14 o superior)
- Python 3.x
- pip (gestor de paquetes de Python)
- Navegador Chrome/Firefox

### Instalación

1. **Backend**:
```bash
cd backend
npm install
npm start
```

2. **Pruebas con Selenium**:
```bash
cd tests/selenium
pip install -r requirements.txt
python test_estudiantes.py
```

3. **Pruebas con Playwright**:
```bash
cd tests/playwright
npm install
npx playwright test
```

## 📊 Ejecución de Pruebas

Ver instrucciones detalladas en `/docs/INFORME_PRUEBAS.md`

## 🔒 Análisis de Seguridad

Los reportes de seguridad se encuentran en `/security/`

## 📹 Video Demostración

[Enlace al video explicativo]

## ✍️ Autor

Proyecto desarrollado para el curso de Pruebas de Software
