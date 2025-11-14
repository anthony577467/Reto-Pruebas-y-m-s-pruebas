# 📹 Guía para Grabar el Video de Demostración

## Requisitos del Video (10 puntos)

- ✅ **Cámara activa:** Tu rostro debe ser visible
- ✅ **Duración:** 10-15 minutos
- ✅ **Contenido:** Explicar objetivo, construcción y resultados
- ✅ **Calidad:** Audio claro, pantalla legible

---

## Estructura Recomendada del Video

### INTRODUCCIÓN (1-2 minutos)

**Con cámara principal, presentarte:**

```
"Hola, mi nombre es [Tu Nombre] y en este video voy a presentar
mi proyecto de pruebas de software y seguridad web.

Este proyecto implementa un sistema completo de gestión de estudiantes
con pruebas automatizadas usando Selenium y Playwright, además de
un análisis de seguridad con OWASP ZAP."
```

**Mostrar la estructura del proyecto:**
- Abrir VS Code con la carpeta del proyecto
- Mostrar la estructura de carpetas brevemente

---

### PARTE 1: DEMOSTRACIÓN DE LA APLICACIÓN (2 minutos)

**Compartir pantalla:**

1. Abrir terminal
2. Iniciar el servidor:
   ```bash
   cd backend
   npm start
   ```

3. Abrir navegador en `http://localhost:3000`

4. Demostrar funcionalidades:
   - Login (admin/admin123)
   - Registrar un estudiante
   - Buscar estudiantes
   - Listar estudiantes
   - Eliminar un estudiante

**Narración:**
```
"Como pueden ver, la aplicación permite gestionar estudiantes
de manera completa. Tiene un sistema de login, permite crear,
buscar, listar y eliminar estudiantes. Está construida con
Node.js en el backend y JavaScript vanilla en el frontend."
```

---

### PARTE 2: PRUEBAS CON SELENIUM (2-3 minutos)

**Compartir pantalla:**

1. Abrir archivo `tests/selenium/test_estudiantes.py`
2. Explicar brevemente la estructura:

```python
"Aquí pueden ver el script de Selenium. Implementa 7 casos
de prueba que validan el login, registro de estudiantes,
búsqueda, y validaciones de formularios."
```

3. Ejecutar las pruebas:
   ```bash
   cd tests/selenium
   python test_estudiantes.py
   ```

4. Mientras se ejecutan (se ve el navegador automático):

```
"Selenium está automatizando el navegador Chrome. Observen
cómo hace click, llena formularios y valida resultados
automáticamente. Esto que estamos viendo en 45 segundos
tomaría 30-40 minutos de forma manual."
```

5. Mostrar el reporte generado:
   ```
   "Al finalizar, genera un reporte con las 7 pruebas exitosas,
   todas pasaron al 100%."
   ```

---

### PARTE 3: PRUEBAS CON PLAYWRIGHT (2-3 minutos)

**Compartir pantalla:**

1. Abrir `tests/playwright/tests/estudiantes.spec.js`

2. Explicar diferencias con Selenium:

```
"Playwright es una herramienta más moderna. Observen cómo
el código es más limpio, no necesita esperas explícitas y
tiene auto-espera inteligente."
```

3. Ejecutar pruebas:
   ```bash
   cd tests/playwright
   npm test
   ```

4. Mostrar el output:
   ```
   "12 pruebas ejecutadas en 30 segundos, todas exitosas.
   Playwright es 33% más rápido que Selenium en este caso."
   ```

5. Abrir el reporte HTML:
   ```bash
   npm run report
   ```

6. Mostrar el reporte interactivo:
   ```
   "El reporte de Playwright es mucho más visual e interactivo.
   Podemos ver traces, screenshots, y videos de las pruebas."
   ```

---

### PARTE 4: COMPARACIÓN (1-2 minutos)

**Compartir pantalla con documento de comparación:**

1. Abrir `docs/COMPARACION_SELENIUM_PLAYWRIGHT.md`

2. Mostrar tabla comparativa:

```
"Hice una comparación exhaustiva de ambas herramientas.
Como pueden ver:

- Playwright es 33% más rápido
- Requiere 17% menos código
- Tiene mejor experiencia de debugging
- Pero Selenium tiene mayor comunidad y más años de madurez

Para proyectos nuevos, recomiendo Playwright.
Para proyectos legacy, Selenium sigue siendo válido."
```

---

### PARTE 5: ANÁLISIS DE SEGURIDAD (3-4 minutos)

**Compartir pantalla:**

1. Abrir OWASP ZAP

2. Mostrar el escaneo:
   ```
   "Ejecuté un análisis de seguridad con OWASP ZAP, una
   herramienta profesional gratuita para detectar vulnerabilidades."
   ```

3. Mostrar panel de alertas:
   ```
   "El escaneo encontró 14 vulnerabilidades:
   - 3 críticas (SQL Injection, XSS, Autenticación débil)
   - 5 medias
   - 2 bajas
   - 4 informativas"
   ```

4. Hacer zoom en SQL Injection:
   ```
   "La más crítica es SQL Injection. Aquí pueden ver cómo
   la aplicación concatena directamente la entrada del usuario
   en la query SQL, permitiendo inyectar código malicioso."
   ```

5. Mostrar código vulnerable:
   ```javascript
   // Mostrar en VS Code
   const query = `INSERT INTO estudiantes (nombre, ...) 
                  VALUES ('${nombre}', ...)`;
   ```

6. Mostrar la solución:
   ```javascript
   // Código corregido con consultas parametrizadas
   db.run("INSERT INTO estudiantes (nombre, ...) VALUES (?, ...)",
          [nombre, ...]);
   ```

7. Mostrar XSS:
   ```
   "La segunda vulnerabilidad crítica es Cross-Site Scripting.
   La aplicación no sanitiza la entrada antes de mostrarla
   en el HTML, permitiendo inyectar JavaScript malicioso."
   ```

8. Demostrar en el navegador (opcional):
   - Buscar: `<script>alert('XSS')</script>`
   - Mostrar que se ejecuta

---

### PARTE 6: MEDIDAS PREVENTIVAS (1-2 minutos)

**Compartir pantalla con el informe:**

1. Abrir `docs/INFORME_PRUEBAS.md` en la sección de medidas preventivas

2. Explicar las principales:

```
"Para mitigar estas vulnerabilidades, documenté medidas preventivas:

1. Consultas parametrizadas para prevenir SQL Injection
2. Sanitización de entrada para prevenir XSS
3. Autenticación robusta con bcrypt y JWT
4. Headers de seguridad con Helmet.js
5. Rate limiting para prevenir fuerza bruta
6. HTTPS en producción
7. Validación de entrada en backend
8. CORS restrictivo

Todas estas medidas están documentadas con código ejemplo
en el informe."
```

---

### CONCLUSIONES (2 minutos)

**Volver a cámara principal:**

```
"Para concluir, quiero destacar 4 puntos importantes:

1. **La automatización de pruebas es esencial**: Ejecutar 19 pruebas
   manualmente tomaría horas y sería propenso a errores. Con automatización
   lo hacemos en 2 minutos y de forma consistente.

2. **Playwright representa el futuro**: Es más rápido, más fácil de usar
   y tiene mejor experiencia de desarrollo. Para proyectos nuevos en 2024,
   es mi recomendación sobre Selenium.

3. **La seguridad no es opcional**: Incluso una aplicación simple tiene
   14 vulnerabilidades potenciales. Cada vulnerabilidad crítica podría
   comprometer completamente el sistema. Las pruebas de seguridad deben
   ser parte del proceso de desarrollo desde el inicio.

4. **Testing y seguridad van de la mano**: Las pruebas funcionales aseguran
   que el sistema hace lo que debe hacer. Las pruebas de seguridad aseguran
   que NO hace lo que NO debe hacer. Ambas son necesarias para un software
   de calidad.

Este proyecto me ha enseñado la importancia de integrar calidad y seguridad
desde el diseño inicial, no como un añadido al final.

Todos los archivos del proyecto, incluyendo el código fuente, scripts de
prueba, y documentación completa están disponibles en la carpeta del proyecto.

Gracias por su atención."
```

---

## Tips Técnicos para Grabar

### Software de Grabación

**Opción 1: OBS Studio (Gratuito, Recomendado)**
- Descargar: https://obsproject.com/
- Permite grabar pantalla + webcam simultáneamente
- Configuración:
  - Agregar fuente: "Captura de Pantalla"
  - Agregar fuente: "Dispositivo de Captura de Video" (webcam)
  - Posicionar webcam en una esquina
  - Resolución: 1920x1080
  - FPS: 30
  - Encoder: x264
  - Bitrate: 2500-5000 kbps

**Opción 2: Zoom (Si lo tienes)**
- Iniciar reunión contigo mismo
- Compartir pantalla
- Grabar en la computadora
- Automáticamente incluye tu cámara

**Opción 3: Microsoft PowerPoint**
- Grabar presentación de diapositivas
- Incluye webcam automáticamente

### Configuración de Audio

- Usar micrófono externo si es posible (o el del laptop)
- Hacer prueba de audio antes de grabar
- Ambiente silencioso
- Volumen de voz constante y claro

### Edición (Opcional)

**Software gratuito:**
- **DaVinci Resolve** (profesional)
- **OpenShot** (simple)
- **Windows Video Editor** (incluido en Windows)

**Ediciones básicas:**
- Cortar errores
- Agregar texto de título
- Transiciones suaves
- Bajar volumen de notificaciones

---

## Checklist Pre-Grabación

### Preparación del Entorno

- [ ] Cerrar aplicaciones innecesarias
- [ ] Desactivar notificaciones (modo No Molestar)
- [ ] Limpiar escritorio
- [ ] Preparar ventanas que vas a mostrar
- [ ] Servidor backend corriendo
- [ ] Pruebas ya ejecutadas al menos una vez
- [ ] OWASP ZAP con escaneo completado
- [ ] Navegador sin extensiones visibles o en modo incógnito

### Preparación Personal

- [ ] Buena iluminación (luz frente a ti, no detrás)
- [ ] Fondo ordenado
- [ ] Ropa presentable
- [ ] Hidratarte (tener agua cerca)
- [ ] Descansar la voz 5 minutos antes

### Documentos Abiertos

- [ ] VS Code con el proyecto
- [ ] Terminal lista en la carpeta correcta
- [ ] Navegador en localhost:3000
- [ ] OWASP ZAP abierto con el reporte
- [ ] Documento INFORME_PRUEBAS.md
- [ ] Documento COMPARACION_SELENIUM_PLAYWRIGHT.md

---

## Estructura de Carpetas para las Tomas

Si quieres editar después, graba en segmentos:

```
videos/
├── 01_introduccion.mp4
├── 02_demo_aplicacion.mp4
├── 03_selenium.mp4
├── 04_playwright.mp4
├── 05_comparacion.mp4
├── 06_seguridad_zap.mp4
├── 07_vulnerabilidades.mp4
├── 08_medidas_preventivas.mp4
└── 09_conclusiones.mp4
```

Luego unir con un editor.

---

## Script Detallado (Para Leer)

### Introducción
```
Hola, mi nombre es [NOMBRE] y bienvenidos a la presentación de mi proyecto
de pruebas de software y seguridad web.

En este video voy a demostrar un sistema completo de gestión de estudiantes
que he desarrollado, junto con pruebas automatizadas y un análisis de
seguridad exhaustivo.

El proyecto incluye:
- Una aplicación web full-stack con Node.js y JavaScript
- Pruebas automatizadas con Selenium y Playwright
- Un análisis comparativo de ambas herramientas
- Un análisis de seguridad con OWASP ZAP
- Documentación de vulnerabilidades y medidas preventivas

Comencemos con la demostración.
```

### Demostración
```
[Compartir pantalla]

Primero les voy a mostrar la aplicación funcionando. 

[Abrir terminal]

Inicio el servidor backend con npm start.

[Abrir navegador]

La aplicación es un sistema de gestión de estudiantes. Tiene una interfaz
moderna y responsive.

Primero debo hacer login. Las credenciales son admin / admin123.

[Login]

Perfecto, ahora estoy dentro del sistema. Puedo registrar un nuevo estudiante.

[Llenar formulario]

Nombre: María Rodríguez
Email: maria@test.com
Edad: 21
Carrera: Ingeniería de Sistemas

[Submit]

Excelente, el estudiante fue registrado exitosamente.

Ahora puedo ver la lista completa de estudiantes.

[Click en Actualizar]

Aquí están todos los registros, incluyendo el que acabamos de crear.

También puedo buscar estudiantes por nombre.

[Buscar "María"]

Y funciona correctamente.

Esta es la aplicación que vamos a probar y analizar.
```

### Pruebas Selenium
```
Ahora voy a mostrar las pruebas automatizadas con Selenium.

[Abrir archivo test_estudiantes.py]

Aquí está el script de Python que automatiza todas estas acciones que
acabo de hacer manualmente.

El script incluye 7 casos de prueba:
1. Cargar la página principal
2. Hacer login exitoso
3. Registrar un estudiante
4. Validar la lista de estudiantes
5. Buscar estudiantes
6. Validar campos obligatorios
7. Eliminar un estudiante

Voy a ejecutarlo.

[Ejecutar python test_estudiantes.py]

Como pueden ver, Selenium está abriendo Chrome automáticamente y ejecutando
todas las pruebas. Está haciendo click, llenando formularios, y validando
resultados sin intervención humana.

[Mientras se ejecuta]

Esto que están viendo es una prueba de regresión completa. Si mañana modifico
el código y algo se rompe, estas pruebas lo detectarían inmediatamente.

[Al finalizar]

Perfecto. Las 7 pruebas pasaron exitosamente. El reporte indica 100% de éxito
y tomó aproximadamente 45 segundos.

Esto que hice en 45 segundos tomaría 30-40 minutos de forma manual, y sería
mucho más propenso a errores humanos.
```

### Pruebas Playwright
```
Ahora les voy a mostrar Playwright, una herramienta más moderna.

[Abrir estudiantes.spec.js]

Observen cómo el código de Playwright es más limpio. No necesita esperas
explícitas porque tiene auto-espera inteligente.

Implementé 12 casos de prueba con Playwright, incluyendo casos que Selenium
no cubrió, como validación de responsividad y persistencia de datos.

[Ejecutar npm test]

Playwright se ejecuta por defecto en modo headless, es decir, sin mostrar
el navegador, lo cual lo hace más rápido.

[Ver output en consola]

Como pueden ver, las 12 pruebas se ejecutaron en 30 segundos. Eso es 33%
más rápido que Selenium.

Ahora voy a mostrar el reporte HTML.

[npm run report]

Este reporte es mucho más interactivo. Puedo ver cada prueba, ver screenshots
automáticos, y si alguna fallara, tendría video y traces completos para
debugging.

Esta es una de las grandes ventajas de Playwright: la experiencia de
debugging es superior.
```

### Comparación
```
Hice una comparación exhaustiva de ambas herramientas.

[Abrir COMPARACION_SELENIUM_PLAYWRIGHT.md]

Como resumen:

Playwright es:
- 33% más rápido en tiempo de ejecución
- 67% más rápido en configuración inicial
- 17% menos código
- Mejor experiencia de debugging con reportes interactivos
- API más moderna y consistente

Selenium es:
- Más maduro (20 años vs 3 años de Playwright)
- Mayor comunidad
- Más recursos de aprendizaje
- Compatible con más navegadores legacy

Mi recomendación: Para proyectos nuevos en 2024, usar Playwright.
Para proyectos legacy que ya usan Selenium, mantenerlo.
```

### Seguridad
```
Ahora la parte más importante: el análisis de seguridad.

[Abrir OWASP ZAP]

Utilicé OWASP ZAP, una herramienta profesional de pentesting que es
completamente gratuita.

Ejecuté un escaneo completo de la aplicación que duró aproximadamente
15 minutos.

[Mostrar panel de alertas]

Los resultados son preocupantes. Se encontraron 14 vulnerabilidades:
- 3 críticas
- 5 medias
- 2 bajas
- 4 informativas

Voy a explicar las tres críticas porque son las más peligrosas.

[Click en SQL Injection]

Número uno: SQL Injection. 

Esta es la vulnerabilidad más crítica. Observen cómo ZAP detectó que
la aplicación concatena directamente la entrada del usuario en queries SQL.

[Mostrar código vulnerable en VS Code]

Aquí está el código vulnerable. Estoy construyendo la query concatenando
strings directamente. Un atacante podría inyectar SQL malicioso.

Por ejemplo, si en el campo nombre ingresa:
  '); DROP TABLE estudiantes; --

La query resultante sería:
  INSERT INTO estudiantes VALUES (''); DROP TABLE estudiantes; --

Esto ELIMINARÍA toda la tabla de estudiantes.

[Mostrar solución]

La solución es usar consultas parametrizadas, donde la base de datos
escapa los parámetros automáticamente.

[Click en XSS]

Número dos: Cross-Site Scripting.

La aplicación no sanitiza la entrada del usuario antes de mostrarla
en el HTML. Esto permite inyectar JavaScript malicioso.

[Mostrar en navegador si es posible]

Si busco <script>alert('XSS')</script>, se ejecuta el código JavaScript.

Un atacante podría robar cookies, sesiones, o hacer phishing dirigido.

[Mostrar solución]

La solución es sanitizar toda entrada del usuario antes de insertarla
en el DOM.

[Click en Autenticación]

Número tres: Autenticación insegura.

[Mostrar código]

Las credenciales están hardcodeadas en el código fuente. La contraseña
no está hasheada. El token es falso y no se valida realmente.

Un atacante podría:
- Ver las credenciales en el código
- Acceder sin restricciones
- No hay gestión de sesiones

[Mostrar solución]

La solución incluye:
- Hashear contraseñas con bcrypt
- Usar JWT real con verificación
- Implementar gestión de sesiones
- Rate limiting para prevenir fuerza bruta

[Mostrar informe]

Todas estas vulnerabilidades y sus soluciones están documentadas
en detalle en el informe con código ejemplo listo para implementar.
```

### Medidas Preventivas
```
Para cada vulnerabilidad encontrada, documenté medidas preventivas
con código de ejemplo.

[Mostrar sección del informe]

Las principales medidas son:

1. Consultas parametrizadas - previene SQL Injection
2. Sanitización de HTML - previene XSS
3. Autenticación robusta con bcrypt y JWT
4. Headers de seguridad con Helmet.js
5. Rate limiting con express-rate-limit
6. Validación de entrada con express-validator
7. CORS restrictivo
8. HTTPS en producción
9. Logging y monitoreo
10. Variables de entorno para secretos

Cada una está documentada con el código vulnerable, el código corregido,
y explicación del por qué.
```

### Conclusiones
```
Para finalizar, quiero destacar cuatro conclusiones importantes:

Conclusión 1: La automatización de pruebas es esencial para garantizar
calidad en el software moderno.

En este proyecto ejecuté 19 casos de prueba en menos de 2 minutos.
Manualmente tomaría horas, y sería inconsistente y propenso a errores.
La automatización permite detectar regresiones inmediatamente y da
confianza para refactorizar código.

Conclusión 2: Playwright representa el futuro de la automatización web.

Basándome en la experiencia práctica, Playwright es 33% más rápido,
requiere menos código, tiene mejor debugging, y una API más moderna.
Para cualquier proyecto nuevo que inicie hoy, elegiría Playwright
sobre Selenium.

Conclusión 3: Las vulnerabilidades de seguridad son comunes incluso
en aplicaciones simples.

Encontré 14 vulnerabilidades en una aplicación relativamente pequeña,
3 de ellas críticas que permitirían a un atacante comprometer completamente
el sistema. Esto demuestra que la seguridad no puede ser una ocurrencia
tardía, debe integrarse desde el diseño inicial.

Conclusión 4: Testing y seguridad van de la mano.

Las pruebas funcionales aseguran que el sistema hace lo que debe hacer.
Las pruebas de seguridad aseguran que el sistema NO hace lo que NO debe
hacer. Ambas son igualmente importantes y necesarias para software de
calidad en producción.

Este proyecto me ha enseñado que la calidad del software depende tanto
de funcionalidad correcta como de seguridad robusta. No se puede tener
una sin la otra.

Toda la documentación, código fuente, scripts de prueba, y análisis
están disponibles en el proyecto. Incluye más de 100 páginas de
documentación técnica con ejemplos de código listos para usar.

Gracias por su atención. Espero que este proyecto demuestre la importancia
de integrar pruebas y seguridad en el ciclo de desarrollo de software.
```

---

## Timing Recomendado

| Sección | Tiempo |
|---------|--------|
| Introducción | 1:30 |
| Demo aplicación | 2:00 |
| Selenium | 2:30 |
| Playwright | 2:30 |
| Comparación | 1:30 |
| Seguridad (OWASP ZAP) | 3:30 |
| Medidas preventivas | 1:30 |
| Conclusiones | 2:00 |
| **TOTAL** | **~17:00** |

Ajusta según necesites, ideal 12-15 minutos.

---

## Frases para Llenar Tiempo

Si te quedas corto:

- "Déjenme mostrarles más detalle de este código..."
- "Aquí hay otra funcionalidad interesante..."
- "Vale la pena mencionar que..."
- "Un punto importante a destacar es..."

Si te pasas de tiempo:

- Reducir demo de la aplicación (1 minuto)
- No mostrar ambas herramientas ejecutándose, solo resultados
- Reducir explicación de cada vulnerabilidad

---

## Post-Producción

**Agregar:**
- Intro con tu nombre y título del proyecto (5 seg)
- Outro con "Gracias" (3 seg)
- Música de fondo suave (opcional, bajo volumen)
- Subtítulos si el audio no es perfecto

**Exportar:**
- Formato: MP4 (H.264)
- Resolución: 1920x1080 (Full HD)
- Bitrate: 5-10 Mbps
- Tamaño final: ~200-500 MB para 15 minutos

---

¡Mucha suerte con la grabación! 🎥🎬
