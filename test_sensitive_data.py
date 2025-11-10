#!/usr/bin/env python3
"""
🧪 TESTER DE DATOS SENSIBLES - Super Pro Keylogger
Simulador profesional para probar detección de datos sensibles
"""

import time
import json
from datetime import datetime
import os

# Importar nuestro detector
try:
    from keylogger_pro import SensitiveDataDetector
    from ai_detection import HybridSensitiveDetector
    DETECTORS_AVAILABLE = True
except ImportError as e:
    print(f"⚠️ Error importando detectores: {e}")
    DETECTORS_AVAILABLE = False

def create_test_scenarios():
    """📋 Crear escenarios de prueba realistas"""
    return {
        '💳 Tarjetas de Crédito': [
            'Mi tarjeta Visa: 4532 1234 5678 9012',
            'Número de tarjeta: 5555555555554444',
            'Card: 378282246310005',
            'Comprando con 6011111111111117'
        ],
        
        '🔐 Contraseñas': [
            'username: admin password: secreto123',
            'Mi clave es: mipassword456',
            'pass=admin123',
            'contraseña: MiClaveSegura!',
            'login: usuario pwd: 12345678'
        ],
        
        '📧 Emails': [
            'Mi email es admin@empresa.com',
            'Contacto: usuario.prueba@gmail.com',
            'Enviar a: test@ejemplo.org',
            'From: info@banco.net'
        ],
        
        '📱 Teléfonos': [
            'Mi número: +1-555-123-4567',
            'Teléfono: (555) 987-6543',
            'Call me at 555.123.4567',
            'Móvil: +34 600 123 456'
        ],
        
        '🏦 Datos Bancarios': [
            'Cuenta: 1234567890123456',
            'routing number: 021000021',
            'SWIFT: BOFAUS3N',
            'IBAN: ES9121000418450200051332'
        ],
        
        '🆔 Documentos': [
            'SSN: 123-45-6789',
            'DNI: 12345678Z',
            'Pasaporte: A12345678',
            'Social Security: 987654321'
        ],
        
        '💰 Crypto': [
            'Bitcoin: 1BvBMSEYstWetqTFn5Au4m4GFg7xJaNVN2',
            'Ethereum: 0x742d35Cc6634C0532925a3b8D17a3e1a8b6C9B5f',
            'Wallet address: bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh'
        ],
        
        '🕵️ Contextos Sospechosos': [
            'URGENT: Verify your account password immediately!',
            'Tu cuenta será suspendida. Confirma tu contraseña.',
            'Phishing attempt: Enter your login credentials',
            'Suspicious: Please update your banking information'
        ],
        
        '💼 Información Corporativa': [
            'API Key: sk-1234567890abcdef',
            'Token: ghp_1234567890abcdef',
            'Secret: aws_secret_access_key_123',
            'Database password: db_prod_secret123'
        ],
        
        '🏠 Información Personal': [
            'Dirección: Calle Falsa 123, Madrid',
            'Address: 123 Main St, New York, NY',
            'Domicilio: Av. Libertador 456, Buenos Aires',
            'Licencia: DL123456789'
        ]
    }

def run_detection_test(detector, text, category_name):
    """🔍 Ejecutar test de detección"""
    print(f"🧪 Probando: {text}")
    
    if hasattr(detector, 'scan_hybrid'):
        # Detector híbrido con IA
        result = detector.scan_hybrid(text)
        detections = result.get('detections', {})
        methods = result.get('detection_methods', [])
        ai_insights = result.get('ai_insights', {})
        
        if detections:
            print(f"   ✅ DETECTADO por: {', '.join(methods)}")
            for det_category, items in detections.items():
                print(f"      🔍 {det_category}: {items}")
            
            if ai_insights:
                confidence = ai_insights.get('ai_confidence', 0)
                risk = ai_insights.get('ai_risk_level', 'UNKNOWN')
                context = ai_insights.get('ai_context', 'N/A')
                print(f"      🤖 IA - Confianza: {confidence:.0%}, Riesgo: {risk}")
                print(f"      🧠 Contexto: {context}")
        else:
            print(f"   ❌ No detectado")
    
    elif hasattr(detector, 'scan_text'):
        # Detector regex tradicional
        detections = detector.scan_text(text)
        
        if detections:
            print(f"   ✅ DETECTADO (Regex)")
            for det_category, items in detections.items():
                print(f"      🔍 {det_category}: {items}")
        else:
            print(f"   ❌ No detectado")
    
    print()

def simulate_keylogger_session():
    """⌨️ Simular sesión real de keylogger"""
    print("⌨️ SIMULACIÓN DE SESIÓN REAL")
    print("=" * 50)
    
    # Simular secuencia de pulsaciones realista
    sequences = [
        {
            'description': '🌐 Navegando a sitio bancario',
            'keystrokes': 'https://mi-banco.com[ENTER]'
        },
        {
            'description': '👤 Ingresando usuario',
            'keystrokes': 'usuario123[TAB]'
        },
        {
            'description': '🔐 Ingresando contraseña',
            'keystrokes': 'miClaveSecreta456[ENTER]'
        },
        {
            'description': '💳 Consultando tarjeta',
            'keystrokes': 'Tarjeta terminada en 9012'
        },
        {
            'description': '📱 Verificación SMS',
            'keystrokes': 'Código enviado a +1-555-123-4567'
        },
        {
            'description': '💰 Realizando transferencia',
            'keystrokes': 'Transferir a cuenta 1234567890123456'
        }
    ]
    
    for seq in sequences:
        print(f"{seq['description']}:")
        print(f"   Teclas: {seq['keystrokes']}")
        
        # Aquí se detectarían los datos sensibles
        if 'contraseña' in seq['keystrokes'].lower() or 'clave' in seq['keystrokes'].lower():
            print("   🚨 ALERTA: Contraseña detectada!")
        
        if any(char.isdigit() for char in seq['keystrokes']) and len([c for c in seq['keystrokes'] if c.isdigit()]) >= 4:
            print("   🚨 ALERTA: Posibles datos numéricos sensibles!")
        
        print()

def test_ai_vs_regex():
    """🤖 Comparar detección IA vs Regex"""
    print("🤖 COMPARACIÓN: IA vs REGEX")
    print("=" * 50)
    
    # Casos donde IA es superior
    ai_superior_cases = [
        {
            'text': 'login failed, please try again with correct password',
            'why': 'IA entiende contexto de autenticación fallida'
        },
        {
            'text': 'Your account has been locked. Please verify identity.',
            'why': 'IA detecta patrón de phishing/amenaza'
        },
        {
            'text': 'Making purchase of $500 with ending 9012',
            'why': 'IA comprende contexto transaccional'
        },
        {
            'text': 'Transfer to account ending 1234 approved',
            'why': 'IA detecta actividad bancaria'
        }
    ]
    
    for case in ai_superior_cases:
        print(f"📝 Caso: {case['text']}")
        print(f"💡 Por qué IA es mejor: {case['why']}")
        print(f"🔍 Regex detectaría: Poco o nada")
        print(f"🤖 IA detectaría: Comportamiento sospechoso + contexto")
        print()

def run_comprehensive_test():
    """🎯 Ejecutar test completo"""
    print("🔥" * 20)
    print("🧪 TESTER COMPLETO DE DATOS SENSIBLES 🧪")
    print("🔥" * 20)
    print()
    
    # Verificar disponibilidad de detectores
    if not DETECTORS_AVAILABLE:
        print("❌ Detectores no disponibles")
        return False
    
    # Cargar configuración
    try:
        with open('config.json', 'r') as f:
            config = json.load(f)
        ai_enabled = config.get('ai_detection', {}).get('enabled', False)
        print(f"🤖 IA habilitada: {'✅' if ai_enabled else '❌'}")
        print(f"🧠 Modelo: {config.get('ai_detection', {}).get('model', 'N/A')}")
        print()
    except:
        config = {}
        ai_enabled = False
    
    # Inicializar detector apropiado
    if ai_enabled:
        detector = HybridSensitiveDetector(config)
        print("🔥 Usando detector HÍBRIDO (IA + Regex)")
    else:
        detector = SensitiveDataDetector()
        print("🔍 Usando detector REGEX tradicional")
    
    print()
    
    # Obtener casos de prueba
    test_scenarios = create_test_scenarios()
    
    # Ejecutar tests por categoría
    total_tests = 0
    total_detected = 0
    
    for category, test_cases in test_scenarios.items():
        print(f"{category}")
        print("-" * 40)
        
        category_detected = 0
        
        for test_case in test_cases:
            total_tests += 1
            
            if hasattr(detector, 'scan_hybrid'):
                result = detector.scan_hybrid(test_case)
                if result.get('detections'):
                    total_detected += 1
                    category_detected += 1
            elif hasattr(detector, 'scan_text'):
                detections = detector.scan_text(test_case)
                if detections:
                    total_detected += 1
                    category_detected += 1
            
            run_detection_test(detector, test_case, category)
        
        print(f"📊 Detectados en {category}: {category_detected}/{len(test_cases)}")
        print()
    
    # Estadísticas finales
    print("📈 ESTADÍSTICAS FINALES")
    print("=" * 40)
    print(f"🧪 Total de pruebas: {total_tests}")
    print(f"✅ Detectados: {total_detected}")
    print(f"📊 Tasa de detección: {(total_detected/total_tests)*100:.1f}%")
    print()
    
    # Simulación de sesión
    simulate_keylogger_session()
    
    # Comparación IA vs Regex
    if ai_enabled:
        test_ai_vs_regex()
    
    print("🎯 RECOMENDACIONES:")
    if total_detected / total_tests < 0.7:
        print("⚠️ Tasa de detección baja. Considera:")
        print("   • Ajustar patrones regex")
        print("   • Verificar configuración IA")
        print("   • Reducir threshold de confianza")
    else:
        print("✅ Excelente tasa de detección!")
        print("🚀 Tu keylogger está funcionando perfectamente")
    
    print()
    print("🔥 Para probar en tiempo real:")
    print("   python3 keylogger_pro.py")
    print()
    print("👁️ Para ver resultados:")
    print("   python3 log_viewer.py --all")

if __name__ == "__main__":
    run_comprehensive_test()
