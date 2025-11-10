#!/usr/bin/env python3
"""
🎯 PROBADOR RÁPIDO - Datos Sensibles
Forma fácil de probar detección escribiendo datos sensibles
"""

import time
import os
from datetime import datetime

# Simular keylogger sin captura real
class SafeSensitiveTester:
    """🧪 Tester seguro para datos sensibles"""
    
    def __init__(self):
        # Cargar detector
        try:
            from keylogger_pro import SensitiveDataDetector
            self.detector = SensitiveDataDetector()
            self.detector_available = True
        except:
            self.detector_available = False
        
        self.test_results = []
    
    def clear_screen(self):
        """🧹 Limpiar pantalla"""
        os.system('clear' if os.name == 'posix' else 'cls')
    
    def test_input(self, text):
        """🔍 Probar texto ingresado"""
        if not self.detector_available:
            return {}
        
        return self.detector.scan_text(text)
    
    def format_results(self, detections):
        """🎨 Formatear resultados"""
        if not detections:
            return "✅ No se detectaron datos sensibles"
        
        result = "🚨 DATOS SENSIBLES DETECTADOS:\n"
        for category, items in detections.items():
            emoji_map = {
                'credit_card': '💳',
                'email': '📧',
                'password_keywords': '🔐',
                'phone': '📱',
                'ssn': '🆔',
                'banking': '🏦'
            }
            
            emoji = emoji_map.get(category, '🔍')
            result += f"   {emoji} {category.upper()}: {', '.join(items)}\n"
        
        return result.strip()
    
    def interactive_test(self):
        """🎯 Modo interactivo para probar"""
        self.clear_screen()
        
        print("🎯" * 20)
        print("🎯 PROBADOR INTERACTIVO DE DATOS SENSIBLES 🎯")
        print("🎯" * 20)
        print()
        
        if not self.detector_available:
            print("❌ Detector no disponible")
            print("💡 Ejecuta desde el directorio del keylogger")
            return
        
        print("📋 INSTRUCCIONES:")
        print("• Escribe cualquier texto que pueda contener datos sensibles")
        print("• El detector analizará automáticamente lo que escribas")
        print("• Escribe 'salir' para terminar")
        print("• Escribe 'ejemplos' para ver ejemplos de prueba")
        print()
        
        test_count = 0
        
        while True:
            try:
                text = input("🔍 Escribe texto a analizar: ").strip()
                
                if not text:
                    continue
                
                if text.lower() in ['salir', 'exit', 'quit']:
                    break
                
                if text.lower() == 'ejemplos':
                    self.show_examples()
                    continue
                
                test_count += 1
                
                # Probar detección
                start_time = time.time()
                detections = self.test_input(text)
                detection_time = (time.time() - start_time) * 1000
                
                # Mostrar resultados
                print(f"\n📊 RESULTADO #{test_count}:")
                print(f"⏱️ Tiempo: {detection_time:.1f}ms")
                print(self.format_results(detections))
                
                # Guardar resultado
                self.test_results.append({
                    'timestamp': datetime.now(),
                    'text': text,
                    'detections': detections,
                    'detection_time': detection_time
                })
                
                print("-" * 60)
                
            except KeyboardInterrupt:
                break
            except Exception as e:
                print(f"❌ Error: {e}")
        
        self.show_summary()
    
    def show_examples(self):
        """📋 Mostrar ejemplos"""
        print("\n📋 EJEMPLOS PARA PROBAR:")
        print()
        
        examples = {
            "💳 Tarjetas": [
                "Mi tarjeta: 4532 1234 5678 9012",
                "Card number: 5555555555554444"
            ],
            "🔐 Contraseñas": [
                "password: secreto123",
                "Mi clave: admin456"
            ],
            "📧 Emails": [
                "admin@empresa.com",
                "usuario@gmail.com"
            ],
            "📱 Teléfonos": [
                "+1-555-123-4567",
                "(555) 987-6543"
            ],
            "🆔 Documentos": [
                "SSN: 123-45-6789",
                "Social: 987654321"
            ]
        }
        
        for category, items in examples.items():
            print(f"{category}:")
            for item in items:
                print(f"   • {item}")
            print()
    
    def show_summary(self):
        """📈 Mostrar resumen"""
        if not self.test_results:
            print("\n📭 No se realizaron pruebas")
            return
        
        print("\n📈 RESUMEN DE LA SESIÓN:")
        print("=" * 50)
        
        total_tests = len(self.test_results)
        detected_tests = len([r for r in self.test_results if r['detections']])
        avg_time = sum(r['detection_time'] for r in self.test_results) / total_tests
        
        print(f"🧪 Total de pruebas: {total_tests}")
        print(f"✅ Con detecciones: {detected_tests}")
        print(f"📊 Tasa de detección: {(detected_tests/total_tests)*100:.1f}%")
        print(f"⏱️ Tiempo promedio: {avg_time:.1f}ms")
        print()
        
        # Mostrar detecciones por categoría
        all_detections = {}
        for result in self.test_results:
            for category, items in result['detections'].items():
                if category not in all_detections:
                    all_detections[category] = 0
                all_detections[category] += len(items)
        
        if all_detections:
            print("📊 DETECCIONES POR CATEGORÍA:")
            for category, count in all_detections.items():
                print(f"   {category}: {count}")
            print()
        
        print("💡 RECOMENDACIONES:")
        if detected_tests / total_tests < 0.5:
            print("   ⚠️ Considera ajustar patrones de detección")
        else:
            print("   ✅ Buen rendimiento de detección")
        
        print("\n🔥 Para probar en tiempo real:")
        print("   python3 keylogger_pro.py")

def run_quick_tests():
    """⚡ Ejecutar tests rápidos predefinidos"""
    print("⚡ TESTS RÁPIDOS PREDEFINIDOS")
    print("=" * 40)
    
    quick_tests = [
        "password: admin123",
        "4532 1234 5678 9012",
        "admin@test.com",
        "+1-555-123-4567",
        "SSN: 123-45-6789",
        "Texto normal sin datos"
    ]
    
    tester = SafeSensitiveTester()
    
    if not tester.detector_available:
        print("❌ Detector no disponible")
        return
    
    for i, test in enumerate(quick_tests, 1):
        print(f"🧪 Test {i}: {test}")
        detections = tester.test_input(test)
        print(f"   {tester.format_results(detections)}")
        print()

if __name__ == "__main__":
    print("🔥 PROBADOR DE DATOS SENSIBLES")
    print("=" * 40)
    print("1. Tests rápidos")
    print("2. Modo interactivo")
    print()
    
    choice = input("Elige opción (1-2): ").strip()
    
    if choice == "1":
        run_quick_tests()
    elif choice == "2":
        tester = SafeSensitiveTester()
        tester.interactive_test()
    else:
        print("🚀 Ejecutando modo interactivo...")
        tester = SafeSensitiveTester()
        tester.interactive_test()
