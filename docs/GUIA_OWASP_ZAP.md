# 🔒 Guía de Análisis de Seguridad con OWASP ZAP

## Paso a Paso para Ejecutar el Análisis

### 1. Preparación del Entorno

#### 1.1 Instalar OWASP ZAP

**Windows:**
1. Descargar desde: https://www.zaproxy.org/download/
2. Elegir "Windows (64) Installer"
3. Ejecutar el instalador
4. Seguir el asistente de instalación

**Alternativa - Versión Portable:**
- Descargar el ZIP
- Extraer en una carpeta
- Ejecutar `ZAP.exe`

#### 1.2 Iniciar el Servidor

```bash
# Asegúrate de tener el servidor corriendo
cd backend
npm install  # Si es la primera vez
npm start

# Deberías ver:
# 🚀 Servidor corriendo en http://localhost:3000
```

---

### 2. Configuración Inicial de ZAP

#### 2.1 Primer Inicio

1. **Abrir OWASP ZAP**
2. Elegir modo: **"No, I do not want to persist this session"** (para pruebas)
3. Click en "Start"

![ZAP Inicio]
*Tomar captura de la pantalla inicial*

#### 2.2 Configurar el Alcance

1. En la barra superior, buscar **"Automated Scan"**
2. Click en el ícono de "Automated Scan" (rayo)
3. En "URL to attack": `http://localhost:3000`
4. Marcar **"Use traditional spider"**
5. Click en **"Attack"**

![ZAP Automated Scan Config]
*Tomar captura de la configuración*

---

### 3. Ejecución del Spider (Rastreador)

El Spider descubre todas las rutas de la aplicación.

**Progreso esperado:**

```
Spider in Progress
URLs found: 5
- http://localhost:3000/
- http://localhost:3000/api/estudiantes
- http://localhost:3000/api/login
- http://localhost:3000/api/buscar
- http://localhost:3000/styles.css
```

**Duración:** ~2-3 minutos

![ZAP Spider Progress]
*Tomar captura mientras el spider está corriendo*

**Tip:** Puedes ver el progreso en la pestaña "Spider" en la parte inferior.

---

### 4. Ejecución del Active Scan

Una vez completado el Spider, ZAP inicia automáticamente el Active Scan.

**¿Qué hace el Active Scan?**
- Envía payloads maliciosos
- Prueba inyecciones SQL
- Busca XSS
- Prueba configuraciones inseguras
- Verifica headers de seguridad

**Duración:** ~10-15 minutos

![ZAP Active Scan Running]
*Tomar captura del active scan en progreso*

**Monitoreo en tiempo real:**
```
Active Scan Progress
━━━━━━━━━━━━━━━━━━━━━━━ 65%

Alerts raised:
🔴 High: 2
🟠 Medium: 3
🟡 Low: 1
```

---

### 5. Análisis de Resultados

#### 5.1 Ver Alertas

1. Click en la pestaña **"Alerts"** (parte inferior)
2. Las alertas están organizadas por severidad
3. Click en cada alerta para ver detalles

![ZAP Alerts Panel]
*Tomar captura del panel de alertas*

#### 5.2 Interpretar una Alerta

Ejemplo - SQL Injection detectada:

```
🔴 SQL Injection [High Risk]

URL: http://localhost:3000/api/estudiantes
Parameter: nombre
Attack: ' OR '1'='1
Evidence: SQLITE_ERROR

Description:
SQL injection may be possible.

Solution:
Use prepared statements with parameterized queries.
```

![ZAP SQL Injection Detail]
*Tomar captura de los detalles de SQL Injection*

---

### 6. Generar Reporte

#### 6.1 Reporte HTML (Recomendado)

1. Menu: **Report → Generate HTML Report**
2. Elegir ubicación: `security/zap_report.html`
3. Click en "Save"

![ZAP Generate Report]
*Tomar captura del diálogo de generar reporte*

#### 6.2 Abrir el Reporte

```bash
# El reporte HTML se puede abrir en cualquier navegador
start security/zap_report.html  # Windows
```

**Contenido del reporte:**
- Resumen ejecutivo
- Lista de vulnerabilidades
- Detalles técnicos
- Recomendaciones

![ZAP HTML Report]
*Tomar captura del reporte generado*

---

### 7. Pruebas Manuales Adicionales

#### 7.1 Probar SQL Injection Manualmente

**En ZAP:**

1. Click derecho en `POST:api/estudiantes`
2. Seleccionar **"Open/Resend with Request Editor"**
3. En el cuerpo, modificar:

```json
{
  "nombre": "Test'); DROP TABLE estudiantes; --",
  "email": "test@test.com",
  "edad": 20,
  "carrera": "Sistemas"
}
```

4. Click en "Send"
5. Observar la respuesta

![ZAP Manual SQL Injection Test]
*Tomar captura de la prueba manual*

#### 7.2 Probar XSS Manualmente

1. En el navegador (con ZAP como proxy si quieres), ir a:
   ```
   http://localhost:3000
   ```

2. Hacer login

3. En el campo de búsqueda, ingresar:
   ```html
   <script>alert('XSS')</script>
   ```

4. Observar si el script se ejecuta

![XSS Test in Browser]
*Tomar captura del XSS ejecutándose*

#### 7.3 Probar Autenticación

**Prueba de credenciales hardcodeadas:**

1. En ZAP, buscar la petición `POST /api/login`
2. Ver la respuesta:

```json
{
  "success": true,
  "token": "fake-jwt-token-12345",
  "message": "Login exitoso"
}
```

3. Probar ese token en cualquier endpoint
4. Observar que NO hay validación real

![ZAP Login Analysis]
*Tomar captura del análisis de login*

---

### 8. Escaneos Específicos

#### 8.1 Escanear Solo SQL Injection

1. Click derecho en un endpoint
2. **Attack → Active Scan**
3. En "Policy", elegir **"SQL Injection"** únicamente
4. Click en "Start Scan"

#### 8.2 Escanear Solo XSS

Similar al anterior, pero elegir **"Cross Site Scripting"**

---

### 9. Configuración Avanzada (Opcional)

#### 9.1 Autenticación Automatizada

Si tu app requiere login para acceder a todas las rutas:

1. Menu: **Tools → Options → Authentication**
2. Configurar método de autenticación
3. Ingresar credenciales

#### 9.2 Exclusiones

Para evitar escanear recursos estáticos:

1. Menu: **Tools → Options → Spider**
2. En "Exclude from Spider", agregar:
   - `.*\\.css`
   - `.*\\.js`
   - `.*\\.jpg`

---

### 10. Checklist de Capturas para el Informe

Asegúrate de tomar las siguientes capturas:

- [ ] Pantalla inicial de OWASP ZAP
- [ ] Configuración del Automated Scan
- [ ] Spider en progreso
- [ ] Active Scan en progreso
- [ ] Panel de alertas con resumen
- [ ] Detalle de SQL Injection
- [ ] Detalle de XSS
- [ ] Detalle de vulnerabilidades de autenticación
- [ ] Headers de seguridad faltantes
- [ ] Reporte HTML generado
- [ ] Prueba manual de SQL Injection
- [ ] Prueba manual de XSS en el navegador

---

### 11. Alternativa: Burp Suite Community

Si prefieres usar Burp Suite en lugar de ZAP:

#### 11.1 Instalación

1. Descargar de: https://portswigger.net/burp/communitydownload
2. Instalar
3. Iniciar Burp Suite

#### 11.2 Configuración del Proxy

1. Configurar navegador para usar proxy: `127.0.0.1:8080`
2. En Burp: **Proxy → Intercept → Intercept is on**
3. Navegar a `http://localhost:3000`
4. Todas las peticiones se capturan en Burp

#### 11.3 Escaneo (Solo en versión Professional)

⚠️ **Nota:** Burp Community **NO** incluye escáner automático.
Solo permite captura y manipulación manual de peticiones.

**Para este proyecto, se recomienda OWASP ZAP** por ser completamente gratuito y con escáner incluido.

---

### 12. Solución de Problemas

#### Error: "No se puede conectar a localhost:3000"

**Solución:**
```bash
# Verificar que el servidor está corriendo
cd backend
npm start

# En otra terminal, verificar
curl http://localhost:3000
```

#### Error: "ZAP no encuentra vulnerabilidades"

**Causas posibles:**
1. El servidor no está corriendo
2. El alcance está mal configurado
3. El Active Scan no se completó

**Solución:**
- Reiniciar el escaneo
- Verificar que el URL es correcto
- Esperar a que el Active Scan complete al 100%

#### Error: "Cannot establish SSL connection"

**Solución:**
Para HTTP (no HTTPS) no es necesaria configuración SSL.
Si tu app usa HTTPS:
1. Menu: **Tools → Options → Dynamic SSL Certificates**
2. Exportar certificado de ZAP
3. Importar en el navegador

---

### 13. Exportar Evidencia Completa

Para el informe, exportar:

**Sesión completa:**
```
File → Persist Session → Guardar en security/zap_session.session
```

**Reporte HTML:**
```
Report → Generate HTML Report → security/zap_report.html
```

**Alertas en JSON:**
```
Report → Export All Alerts to File → security/alerts.json
```

---

### 14. Comando CLI (Avanzado)

Si quieres automatizar el escaneo:

```bash
# Windows (PowerShell)
& "C:\Program Files\ZAP\Zed Attack Proxy\zap.bat" `
  -cmd `
  -quickurl http://localhost:3000 `
  -quickprogress `
  -quickout security/zap_report.html

# Linux/Mac
zap.sh -cmd -quickurl http://localhost:3000 -quickprogress -quickout security/zap_report.html
```

---

## Resumen de Tiempos

| Actividad | Tiempo Estimado |
|-----------|----------------|
| Instalación de ZAP | 5 min |
| Configuración inicial | 3 min |
| Spider | 2-3 min |
| Active Scan | 10-15 min |
| Análisis de resultados | 10 min |
| Generación de reportes | 2 min |
| Pruebas manuales | 10 min |
| **TOTAL** | **~45 min** |

---

## Recursos Adicionales

**Video tutoriales:**
- "OWASP ZAP Tutorial for Beginners" - YouTube
- "How to use OWASP ZAP" - PortSwigger

**Documentación:**
- https://www.zaproxy.org/getting-started/
- https://www.zaproxy.org/docs/desktop/start/

**Comunidad:**
- https://groups.google.com/g/zaproxy-users
- https://github.com/zaproxy/zaproxy/issues

---

## Conclusión

Siguiendo esta guía paso a paso, deberías poder:
- ✅ Instalar y configurar OWASP ZAP
- ✅ Ejecutar escaneos automatizados
- ✅ Analizar vulnerabilidades
- ✅ Generar reportes profesionales
- ✅ Realizar pruebas manuales
- ✅ Documentar hallazgos con capturas

**¡Importante!** Este análisis se realizó en un entorno de pruebas controlado. Las vulnerabilidades encontradas fueron **intencionalmente dejadas** para fines educativos.

En un proyecto real:
- Corregir **TODAS** las vulnerabilidades críticas
- Implementar las medidas preventivas
- Realizar pentesting profesional antes de producción
