"""
Test automatizado con Selenium - Sistema de Gestión de Estudiantes
Este script realiza pruebas funcionales completas del sistema
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService
import time
import sys
import os

class TestSistemaEstudiantes:
    
    def __init__(self):
        """Inicializar el driver de Chrome o Edge"""
        print("🚀 Iniciando pruebas con Selenium...")
        
        # Intentar con diferentes navegadores
        self.driver = None
        
        # Opción 1: Intentar Chrome con el driver del sistema
        try:
            print("Intentando Chrome...")
            options = webdriver.ChromeOptions()
            options.add_argument('--start-maximized')
            # options.add_argument('--headless')  # Descomentar para modo sin interfaz
            
            self.driver = webdriver.Chrome(options=options)
            print("✅ Chrome iniciado exitosamente")
        except Exception as e:
            print(f"⚠️ Chrome no disponible: {e}")
            
            # Opción 2: Intentar Edge (viene instalado en Windows)
            try:
                print("Intentando Edge...")
                options = webdriver.EdgeOptions()
                options.add_argument('--start-maximized')
                
                self.driver = webdriver.Edge(options=options)
                print("✅ Edge iniciado exitosamente")
            except Exception as e2:
                print(f"❌ Edge tampoco disponible: {e2}")
                print("\n💡 SOLUCIÓN:")
                print("1. Instala Chrome desde: https://www.google.com/chrome/")
                print("2. O descarga ChromeDriver desde: https://chromedriver.chromium.org/")
                print("3. O usa Edge que viene con Windows")
                sys.exit(1)
        
        self.wait = WebDriverWait(self.driver, 10)
        self.base_url = "http://localhost:3000"
        self.resultados = []
        
    def log_resultado(self, prueba, resultado, detalles=""):
        """Registrar resultado de prueba"""
        status = "✅ PASÓ" if resultado else "❌ FALLÓ"
        mensaje = f"{status} - {prueba}"
        if detalles:
            mensaje += f" | {detalles}"
        print(mensaje)
        self.resultados.append({
            'prueba': prueba,
            'resultado': resultado,
            'detalles': detalles
        })
        
    def test_1_cargar_pagina(self):
        """Prueba 1: Verificar que la página carga correctamente"""
        try:
            print("\n📋 Prueba 1: Cargar página principal")
            self.driver.get(self.base_url)
            time.sleep(2)
            
            # Verificar título
            titulo = self.driver.title
            assert "Sistema de Gestión de Estudiantes" in titulo
            
            # Verificar que existe el formulario de login
            login_form = self.driver.find_element(By.ID, "login-form")
            assert login_form.is_displayed()
            
            self.log_resultado("Cargar página principal", True, f"Título: {titulo}")
            return True
            
        except Exception as e:
            self.log_resultado("Cargar página principal", False, str(e))
            return False
            
    def test_2_login_exitoso(self):
        """Prueba 2: Realizar login exitoso"""
        try:
            print("\n🔐 Prueba 2: Login exitoso")
            
            # Encontrar campos de login
            username_input = self.wait.until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            password_input = self.driver.find_element(By.ID, "password")
            login_button = self.driver.find_element(By.CSS_SELECTOR, "#login-form button[type='submit']")
            
            # Llenar formulario
            username_input.clear()
            username_input.send_keys("admin")
            password_input.clear()
            password_input.send_keys("admin123")
            
            time.sleep(1)
            
            # Click en botón de login
            login_button.click()
            
            # Esperar a que aparezca el mensaje de éxito
            time.sleep(2)
            
            # Verificar que se muestra el contenido principal
            main_content = self.wait.until(
                EC.visibility_of_element_located((By.ID, "main-content"))
            )
            assert main_content.is_displayed()
            
            self.log_resultado("Login exitoso", True, "Acceso concedido con credenciales válidas")
            return True
            
        except Exception as e:
            self.log_resultado("Login exitoso", False, str(e))
            return False
            
    def test_3_registrar_estudiante(self):
        """Prueba 3: Registrar un nuevo estudiante"""
        try:
            print("\n📝 Prueba 3: Registrar nuevo estudiante")
            
            # Encontrar campos del formulario
            nombre_input = self.wait.until(
                EC.presence_of_element_located((By.ID, "nombre"))
            )
            email_input = self.driver.find_element(By.ID, "email")
            edad_input = self.driver.find_element(By.ID, "edad")
            carrera_select = Select(self.driver.find_element(By.ID, "carrera"))
            
            # Datos de prueba
            nombre_test = "Ana Martínez Test"
            email_test = "ana.test@example.com"
            edad_test = "23"
            
            # Llenar formulario
            nombre_input.clear()
            nombre_input.send_keys(nombre_test)
            
            email_input.clear()
            email_input.send_keys(email_test)
            
            edad_input.clear()
            edad_input.send_keys(edad_test)
            
            carrera_select.select_by_visible_text("Ingeniería de Sistemas")
            
            time.sleep(1)
            
            # Submit formulario
            submit_button = self.driver.find_element(By.CSS_SELECTOR, "#estudiante-form button[type='submit']")
            submit_button.click()
            
            # Esperar mensaje de éxito
            time.sleep(2)
            mensaje = self.wait.until(
                EC.visibility_of_element_located((By.ID, "form-message"))
            )
            
            assert "exitosamente" in mensaje.text.lower() or "creado" in mensaje.text.lower()
            
            self.log_resultado("Registrar estudiante", True, f"Estudiante '{nombre_test}' registrado")
            return True
            
        except Exception as e:
            self.log_resultado("Registrar estudiante", False, str(e))
            return False
            
    def test_4_validar_lista_estudiantes(self):
        """Prueba 4: Verificar que la lista de estudiantes se muestra"""
        try:
            print("\n📋 Prueba 4: Validar lista de estudiantes")
            
            # Click en botón de actualizar
            refresh_btn = self.driver.find_element(By.ID, "refresh-btn")
            refresh_btn.click()
            
            time.sleep(2)
            
            # Verificar que hay estudiantes en la lista
            estudiantes_list = self.driver.find_element(By.ID, "estudiantes-list")
            estudiantes = estudiantes_list.find_elements(By.CLASS_NAME, "estudiante-item")
            
            cantidad = len(estudiantes)
            assert cantidad > 0, "No se encontraron estudiantes en la lista"
            
            self.log_resultado("Validar lista de estudiantes", True, f"Se encontraron {cantidad} estudiantes")
            return True
            
        except Exception as e:
            self.log_resultado("Validar lista de estudiantes", False, str(e))
            return False
            
    def test_5_buscar_estudiante(self):
        """Prueba 5: Buscar un estudiante específico"""
        try:
            print("\n🔍 Prueba 5: Buscar estudiante")
            
            # Encontrar campo de búsqueda
            search_input = self.driver.find_element(By.ID, "search-input")
            search_btn = self.driver.find_element(By.ID, "search-btn")
            
            # Realizar búsqueda
            termino_busqueda = "Ana"
            search_input.clear()
            search_input.send_keys(termino_busqueda)
            
            time.sleep(1)
            search_btn.click()
            
            # Esperar resultados
            time.sleep(2)
            search_results = self.driver.find_element(By.ID, "search-results")
            
            assert termino_busqueda.lower() in search_results.text.lower() or "resultados" in search_results.text.lower()
            
            self.log_resultado("Buscar estudiante", True, f"Búsqueda realizada para: '{termino_busqueda}'")
            return True
            
        except Exception as e:
            self.log_resultado("Buscar estudiante", False, str(e))
            return False
            
    def test_6_validar_campos_obligatorios(self):
        """Prueba 6: Validar que los campos obligatorios funcionan"""
        try:
            print("\n⚠️ Prueba 6: Validar campos obligatorios")
            
            # Scroll hacia el formulario
            form = self.driver.find_element(By.ID, "estudiante-form")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", form)
            time.sleep(1)
            
            # Limpiar el formulario
            nombre_input = self.driver.find_element(By.ID, "nombre")
            nombre_input.clear()
            
            # Intentar submit sin llenar campos
            submit_button = self.driver.find_element(By.CSS_SELECTOR, "#estudiante-form button[type='submit']")
            submit_button.click()
            
            time.sleep(1)
            
            # Verificar que el navegador muestra validación HTML5
            validation_message = nombre_input.get_attribute("validationMessage")
            
            assert validation_message != "", "No se mostró mensaje de validación"
            
            self.log_resultado("Validar campos obligatorios", True, "Validación HTML5 funcionando")
            return True
            
        except Exception as e:
            self.log_resultado("Validar campos obligatorios", False, str(e))
            return False
            
    def test_7_eliminar_estudiante(self):
        """Prueba 7: Eliminar un estudiante"""
        try:
            print("\n🗑️ Prueba 7: Eliminar estudiante")
            
            # Scroll hacia la lista
            lista = self.driver.find_element(By.ID, "estudiantes-list")
            self.driver.execute_script("arguments[0].scrollIntoView(true);", lista)
            time.sleep(1)
            
            # Encontrar todos los botones de eliminar
            delete_buttons = self.driver.find_elements(By.CLASS_NAME, "btn-danger")
            
            if len(delete_buttons) > 0:
                # Click en el primer botón de eliminar
                delete_buttons[0].click()
                time.sleep(1)
                
                # Manejar el alert de confirmación
                alert = self.driver.switch_to.alert
                alert.accept()
                
                time.sleep(2)
                
                self.log_resultado("Eliminar estudiante", True, "Estudiante eliminado correctamente")
                return True
            else:
                self.log_resultado("Eliminar estudiante", False, "No hay estudiantes para eliminar")
                return False
                
        except Exception as e:
            self.log_resultado("Eliminar estudiante", False, str(e))
            return False
            
    def generar_reporte(self):
        """Generar reporte final de las pruebas"""
        print("\n" + "="*70)
        print("📊 REPORTE FINAL DE PRUEBAS CON SELENIUM")
        print("="*70)
        
        total = len(self.resultados)
        exitosas = sum(1 for r in self.resultados if r['resultado'])
        fallidas = total - exitosas
        porcentaje = (exitosas / total * 100) if total > 0 else 0
        
        print(f"\nTotal de pruebas: {total}")
        print(f"✅ Exitosas: {exitosas}")
        print(f"❌ Fallidas: {fallidas}")
        print(f"📈 Porcentaje de éxito: {porcentaje:.1f}%")
        
        print("\n📋 Detalle de pruebas:")
        for i, resultado in enumerate(self.resultados, 1):
            status = "✅" if resultado['resultado'] else "❌"
            print(f"\n{i}. {status} {resultado['prueba']}")
            if resultado['detalles']:
                print(f"   └─ {resultado['detalles']}")
        
        print("\n" + "="*70)
        
        # Guardar reporte en archivo
        with open('reporte_selenium.txt', 'w', encoding='utf-8') as f:
            f.write("REPORTE DE PRUEBAS AUTOMATIZADAS CON SELENIUM\n")
            f.write("="*70 + "\n\n")
            f.write(f"Total de pruebas: {total}\n")
            f.write(f"Exitosas: {exitosas}\n")
            f.write(f"Fallidas: {fallidas}\n")
            f.write(f"Porcentaje de éxito: {porcentaje:.1f}%\n\n")
            
            for i, resultado in enumerate(self.resultados, 1):
                status = "EXITOSO" if resultado['resultado'] else "FALLIDO"
                f.write(f"{i}. [{status}] {resultado['prueba']}\n")
                if resultado['detalles']:
                    f.write(f"   Detalles: {resultado['detalles']}\n")
                f.write("\n")
        
        print("\n💾 Reporte guardado en: reporte_selenium.txt")
        
    def ejecutar_todas_las_pruebas(self):
        """Ejecutar todas las pruebas en secuencia"""
        try:
            print("\n" + "="*70)
            print("🧪 INICIANDO SUITE DE PRUEBAS AUTOMATIZADAS CON SELENIUM")
            print("="*70)
            
            # Ejecutar pruebas en orden
            self.test_1_cargar_pagina()
            self.test_2_login_exitoso()
            time.sleep(1)
            self.test_3_registrar_estudiante()
            time.sleep(1)
            self.test_4_validar_lista_estudiantes()
            time.sleep(1)
            self.test_5_buscar_estudiante()
            time.sleep(1)
            self.test_6_validar_campos_obligatorios()
            time.sleep(1)
            self.test_7_eliminar_estudiante()
            
            # Generar reporte
            self.generar_reporte()
            
        except Exception as e:
            print(f"\n❌ Error general en la ejecución: {str(e)}")
            
        finally:
            # Mantener navegador abierto por 5 segundos para visualización
            print("\n⏳ Manteniendo navegador abierto 5 segundos...")
            time.sleep(5)
            self.driver.quit()
            print("✅ Pruebas completadas y navegador cerrado\n")

def main():
    """Función principal"""
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║   PRUEBAS AUTOMATIZADAS CON SELENIUM                  ║
    ║   Sistema de Gestión de Estudiantes                   ║
    ╚════════════════════════════════════════════════════════╝
    """)
    
    print("⚠️  IMPORTANTE: Asegúrate de que el servidor esté corriendo en http://localhost:3000\n")
    
    respuesta = input("¿El servidor está corriendo? (s/n): ")
    
    if respuesta.lower() != 's':
        print("\n❌ Por favor, inicia el servidor primero con: cd backend && npm start")
        sys.exit(1)
    
    # Ejecutar pruebas
    test = TestSistemaEstudiantes()
    test.ejecutar_todas_las_pruebas()

if __name__ == "__main__":
    main()
