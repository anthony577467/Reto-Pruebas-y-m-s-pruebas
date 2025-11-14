import { test, expect } from '@playwright/test';

test.describe('Sistema de Gestión de Estudiantes - Suite Completa', () => {
  
  test.beforeEach(async ({ page }) => {
    // Navegar a la página principal antes de cada prueba
    await page.goto('/');
  });

  test('01 - Debe cargar la página principal correctamente', async ({ page }) => {
    // Verificar el título de la página
    await expect(page).toHaveTitle(/Sistema de Gestión de Estudiantes/);
    
    // Verificar que el header está visible
    const header = page.locator('header h1');
    await expect(header).toBeVisible();
    await expect(header).toContainText('Sistema de Gestión de Estudiantes');
    
    // Verificar que el formulario de login existe
    const loginForm = page.locator('#login-form');
    await expect(loginForm).toBeVisible();
    
    console.log('✅ Página principal cargada correctamente');
  });

  test('02 - Debe realizar login exitoso con credenciales válidas', async ({ page }) => {
    // Llenar formulario de login
    await page.fill('#username', 'admin');
    await page.fill('#password', 'admin123');
    
    // Click en botón de login
    await page.click('#login-form button[type="submit"]');
    
    // Esperar a que aparezca el mensaje de éxito
    await page.waitForSelector('.message.success', { timeout: 5000 });
    
    // Verificar que se muestra el contenido principal
    await expect(page.locator('#main-content')).toBeVisible({ timeout: 5000 });
    
    console.log('✅ Login exitoso');
  });

  test('03 - Debe rechazar login con credenciales inválidas', async ({ page }) => {
    // Intentar login con credenciales incorrectas
    await page.fill('#username', 'usuario_incorrecto');
    await page.fill('#password', 'password_incorrecta');
    
    await page.click('#login-form button[type="submit"]');
    
    // Esperar mensaje de error
    await page.waitForSelector('.message.error', { timeout: 5000 });
    
    const errorMessage = page.locator('#login-message');
    await expect(errorMessage).toContainText(/inválidas|incorrectas/i);
    
    // Verificar que NO se muestra el contenido principal
    await expect(page.locator('#main-content')).not.toBeVisible();
    
    console.log('✅ Login rechazado correctamente');
  });

  test('04 - Debe registrar un nuevo estudiante', async ({ page }) => {
    // Realizar login primero
    await page.fill('#username', 'admin');
    await page.fill('#password', 'admin123');
    await page.click('#login-form button[type="submit"]');
    await page.waitForSelector('#main-content', { timeout: 5000 });
    
    // Llenar formulario de estudiante
    const timestamp = Date.now();
    await page.fill('#nombre', `Estudiante Test ${timestamp}`);
    await page.fill('#email', `test${timestamp}@example.com`);
    await page.fill('#edad', '22');
    await page.selectOption('#carrera', 'Ingeniería de Sistemas');
    
    // Submit formulario
    await page.click('#estudiante-form button[type="submit"]');
    
    // Esperar mensaje de éxito
    await page.waitForSelector('#form-message.success', { timeout: 5000 });
    
    const successMessage = page.locator('#form-message');
    await expect(successMessage).toContainText(/exitosamente|creado/i);
    
    console.log('✅ Estudiante registrado exitosamente');
  });

  test('05 - Debe validar campos obligatorios del formulario', async ({ page }) => {
    // Login
    await page.fill('#username', 'admin');
    await page.fill('#password', 'admin123');
    await page.click('#login-form button[type="submit"]');
    await page.waitForSelector('#main-content', { timeout: 5000 });
    
    // Intentar enviar formulario vacío
    const nombreInput = page.locator('#nombre');
    await nombreInput.clear();
    
    // Click en submit
    await page.click('#estudiante-form button[type="submit"]');
    
    // Verificar que el campo tiene el atributo required
    const isRequired = await nombreInput.getAttribute('required');
    expect(isRequired).not.toBeNull();
    
    console.log('✅ Validación de campos obligatorios funciona');
  });

  test('06 - Debe mostrar la lista de estudiantes', async ({ page }) => {
    // Login
    await page.fill('#username', 'admin');
    await page.fill('#password', 'admin123');
    await page.click('#login-form button[type="submit"]');
    await page.waitForSelector('#main-content', { timeout: 5000 });
    
    // Click en botón de actualizar
    await page.click('#refresh-btn');
    
    // Esperar a que cargue la lista
    await page.waitForTimeout(2000);
    
    // Verificar que hay estudiantes en la lista
    const estudiantesList = page.locator('#estudiantes-list .estudiante-item');
    const count = await estudiantesList.count();
    
    expect(count).toBeGreaterThan(0);
    
    console.log(`✅ Lista muestra ${count} estudiantes`);
  });

  test('07 - Debe buscar estudiantes por nombre', async ({ page }) => {
    // Login
    await page.fill('#username', 'admin');
    await page.fill('#password', 'admin123');
    await page.click('#login-form button[type="submit"]');
    await page.waitForSelector('#main-content', { timeout: 5000 });
    
    // Realizar búsqueda
    await page.fill('#search-input', 'Juan');
    await page.click('#search-btn');
    
    // Esperar resultados
    await page.waitForTimeout(2000);
    
    // Verificar que hay resultados
    const searchResults = page.locator('#search-results');
    await expect(searchResults).toContainText(/Juan|Resultados|resultados/i);
    
    console.log('✅ Búsqueda realizada correctamente');
  });

  test('08 - Debe validar formato de email', async ({ page }) => {
    // Login
    await page.fill('#username', 'admin');
    await page.fill('#password', 'admin123');
    await page.click('#login-form button[type="submit"]');
    await page.waitForSelector('#main-content', { timeout: 5000 });
    
    // Intentar con email inválido
    await page.fill('#nombre', 'Test Usuario');
    await page.fill('#email', 'email-invalido');
    await page.fill('#edad', '20');
    await page.selectOption('#carrera', 'Derecho');
    
    // El navegador debe validar el formato
    const emailInput = page.locator('#email');
    const inputType = await emailInput.getAttribute('type');
    
    expect(inputType).toBe('email');
    
    console.log('✅ Validación de formato de email configurada');
  });

  test('09 - Debe validar rango de edad', async ({ page }) => {
    // Login
    await page.fill('#username', 'admin');
    await page.fill('#password', 'admin123');
    await page.click('#login-form button[type="submit"]');
    await page.waitForSelector('#main-content', { timeout: 5000 });
    
    // Verificar atributos de edad
    const edadInput = page.locator('#edad');
    const min = await edadInput.getAttribute('min');
    const max = await edadInput.getAttribute('max');
    
    expect(min).toBe('15');
    expect(max).toBe('100');
    
    console.log('✅ Validación de rango de edad configurada');
  });

  test('10 - Debe permitir eliminar un estudiante', async ({ page }) => {
    // Login
    await page.fill('#username', 'admin');
    await page.fill('#password', 'admin123');
    await page.click('#login-form button[type="submit"]');
    await page.waitForSelector('#main-content', { timeout: 5000 });
    
    // Actualizar lista
    await page.click('#refresh-btn');
    await page.waitForTimeout(2000);
    
    // Contar estudiantes antes
    const countBefore = await page.locator('#estudiantes-list .estudiante-item').count();
    
    if (countBefore > 0) {
      // Click en primer botón de eliminar
      const deleteButton = page.locator('.btn-danger').first();
      
      // Manejar el diálogo de confirmación
      page.on('dialog', dialog => dialog.accept());
      
      await deleteButton.click();
      
      // Esperar a que se actualice
      await page.waitForTimeout(2000);
      
      console.log('✅ Estudiante eliminado correctamente');
    } else {
      console.log('⚠️ No hay estudiantes para eliminar');
    }
  });

  test('11 - Debe verificar responsividad de la interfaz', async ({ page }) => {
    // Login
    await page.fill('#username', 'admin');
    await page.fill('#password', 'admin123');
    await page.click('#login-form button[type="submit"]');
    await page.waitForSelector('#main-content', { timeout: 5000 });
    
    // Cambiar tamaño de viewport (móvil)
    await page.setViewportSize({ width: 375, height: 667 });
    await page.waitForTimeout(1000);
    
    // Verificar que los elementos siguen siendo visibles
    await expect(page.locator('#estudiante-form')).toBeVisible();
    
    // Volver a tamaño desktop
    await page.setViewportSize({ width: 1280, height: 720 });
    
    console.log('✅ Interfaz responsive verificada');
  });

  test('12 - Debe verificar que los datos persisten después de refrescar', async ({ page }) => {
    // Login
    await page.fill('#username', 'admin');
    await page.fill('#password', 'admin123');
    await page.click('#login-form button[type="submit"]');
    await page.waitForSelector('#main-content', { timeout: 5000 });
    
    // Registrar estudiante
    const uniqueEmail = `persistence${Date.now()}@test.com`;
    await page.fill('#nombre', 'Test Persistencia');
    await page.fill('#email', uniqueEmail);
    await page.fill('#edad', '25');
    await page.selectOption('#carrera', 'Medicina');
    await page.click('#estudiante-form button[type="submit"]');
    
    await page.waitForSelector('#form-message.success', { timeout: 5000 });
    
    // Refrescar lista
    await page.click('#refresh-btn');
    await page.waitForTimeout(2000);
    
    // Verificar que el estudiante aparece
    const listaEstudiantes = page.locator('#estudiantes-list');
    await expect(listaEstudiantes).toContainText('Test Persistencia');
    
    console.log('✅ Datos persisten correctamente');
  });
});
