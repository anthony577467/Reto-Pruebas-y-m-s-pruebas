"""
Script simplificado de pruebas con Selenium usando Edge
Este script usa Microsoft Edge que viene preinstalado en Windows 10/11
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time
import sys

class TestSistemaEstudiantesEdge:
    
    def __init__(self):
        """Inicializar el driver de Edge"""
        print("🚀 Iniciando pruebas con Selenium (Edge)...")
        
        try:
            options = webdriver.EdgeOptions()
            options.add_argument('--start-maximized')
            
            self.driver = webdriver.Edge(options=options)
            print("✅ Edge iniciado exitosamente")
        except Exception as e:
            print(f"❌ Error al iniciar Edge: {e}")
            print("\n💡 SOLUCIÓN:")
            print("Ejecuta: pip install selenium --upgrade")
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
            
            titulo = self.driver.title
            assert "Sistema de Gestión de Estudiantes" in titulo
            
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
            
            username_input = self.wait.until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            password_input = self.driver.find_element(By.ID, "password")
            login_button = self.driver.find_element(By.CSS_SELECTOR, "#login-form button[type='submit']")
            
            username_input.clear()
            username_input.send_keys("admin")
            password_input.clear()
            password_input.send_keys("admin123")
            
            time.sleep(1)
            login_button.click()
            time.sleep(2)
            
            main_content = self.wait.until(
                EC.visibility_of_element_located((By.ID, "main-content"))
            )
            assert main_content.is_displayed()
            
            self.log_resultado("Login exitoso", True, "Acceso concedido")
            return True
            
        except Exception as e:
            self.log_resultado("Login exitoso", False, str(e))
            return False
            
    def test_3_registrar_estudiante(self):
        """Prueba 3: Registrar un nuevo estudiante"""
        try:
            print("\n📝 Prueba 3: Registrar nuevo estudiante")
            
            nombre_input = self.wait.until(
                EC.presence_of_element_located((By.ID, "nombre"))
            )
            email_input = self.driver.find_element(By.ID, "email")
            edad_input = self.driver.find_element(By.ID, "edad")
            carrera_select = Select(self.driver.find_element(By.ID, "carrera"))
            
            nombre_test = "Ana Martínez Test"
            email_test = "ana.test@example.com"
            edad_test = "23"
            
            nombre_input.clear()
            nombre_input.send_keys(nombre_test)
            
            email_input.clear()
            email_input.send_keys(email_test)
            
            edad_input.clear()
            edad_input.send_keys(edad_test)
            
            carrera_select.select_by_visible_text("Ingeniería de Sistemas")
            
            time.sleep(1)
            
            submit_button = self.driver.find_element(By.CSS_SELECTOR, "#estudiante-form button[type='submit']")
            submit_button.click()
            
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
            
            refresh_btn = self.driver.find_element(By.ID, "refresh-btn")
            refresh_btn.click()
            
            time.sleep(2)
            
            estudiantes_list = self.driver.find_element(By.ID, "estudiantes-list")
            estudiantes = estudiantes_list.find_elements(By.CLASS_NAME, "estudiante-item")
            
            cantidad = len(estudiantes)
            assert cantidad > 0, "No se encontraron estudiantes"
            
            self.log_resultado("Validar lista de estudiantes", True, f"{cantidad} estudiantes encontrados")
            return True
            
        except Exception as e:
            self.log_resultado("Validar lista de estudiantes", False, str(e))
            return False
            
    def test_5_buscar_estudiante(self):
        """Prueba 5: Buscar un estudiante"""
        try:
            print("\n🔍 Prueba 5: Buscar estudiante")
            
            search_input = self.driver.find_element(By.ID, "search-input")
            search_btn = self.driver.find_element(By.ID, "search-btn")
            
            termino_busqueda = "Ana"
            search_input.clear()
            search_input.send_keys(termino_busqueda)
            
            time.sleep(1)
            search_btn.click()
            
            time.sleep(2)
            search_results = self.driver.find_element(By.ID, "search-results")
            
            assert termino_busqueda.lower() in search_results.text.lower() or "resultados" in search_results.text.lower()
            
            self.log_resultado("Buscar estudiante", True, f"Búsqueda: '{termino_busqueda}'")
            return True
            
        except Exception as e:
            self.log_resultado("Buscar estudiante", False, str(e))
            return False
            
    def generar_reporte(self):
        """Generar reporte final"""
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
        
        # Guardar reporte
        with open('reporte_selenium_edge.txt', 'w', encoding='utf-8') as f:
            f.write("REPORTE DE PRUEBAS CON SELENIUM (Edge)\n")
            f.write("="*70 + "\n\n")
            f.write(f"Total: {total} | Exitosas: {exitosas} | Fallidas: {fallidas}\n")
            f.write(f"Porcentaje de éxito: {porcentaje:.1f}%\n\n")
            
            for i, resultado in enumerate(self.resultados, 1):
                status = "EXITOSO" if resultado['resultado'] else "FALLIDO"
                f.write(f"{i}. [{status}] {resultado['prueba']}\n")
                if resultado['detalles']:
                    f.write(f"   {resultado['detalles']}\n")
                f.write("\n")
        
        print("\n💾 Reporte guardado en: reporte_selenium_edge.txt")
        
    def ejecutar_todas_las_pruebas(self):
        """Ejecutar todas las pruebas"""
        try:
            print("\n" + "="*70)
            print("🧪 SUITE DE PRUEBAS CON SELENIUM (Edge)")
            print("="*70)
            
            self.test_1_cargar_pagina()
            self.test_2_login_exitoso()
            time.sleep(1)
            self.test_3_registrar_estudiante()
            time.sleep(1)
            self.test_4_validar_lista_estudiantes()
            time.sleep(1)
            self.test_5_buscar_estudiante()
            
            self.generar_reporte()
            
        except Exception as e:
            print(f"\n❌ Error general: {str(e)}")
            
        finally:
            print("\n⏳ Manteniendo navegador abierto 5 segundos...")
            time.sleep(5)
            self.driver.quit()
            print("✅ Pruebas completadas\n")

def main():
    """Función principal"""
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║   PRUEBAS AUTOMATIZADAS CON SELENIUM (Edge)           ║
    ║   Sistema de Gestión de Estudiantes                   ║
    ╚════════════════════════════════════════════════════════╝
    """)
    
    print("⚠️  IMPORTANTE: El servidor debe estar corriendo en http://localhost:3000\n")
    
    respuesta = input("¿El servidor está corriendo? (s/n): ")
    
    if respuesta.lower() != 's':
        print("\n❌ Inicia el servidor primero: cd backend && npm start")
        sys.exit(1)
    
    test = TestSistemaEstudiantesEdge()
    test.ejecutar_todas_las_pruebas()

if __name__ == "__main__":
    main()
