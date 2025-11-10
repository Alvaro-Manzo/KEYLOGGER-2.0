#!/usr/bin/env python3
"""
🤖 CONFIGURADOR DE GEMINI AI
Configurador fácil para integrar tu API de Gemini
"""

import json
import os
import sys

def update_config_with_gemini():
    """🔧 Actualizar configuración con API de Gemini"""
    print("🤖" * 20)
    print("🤖 CONFIGURADOR DE GEMINI AI 🤖")
    print("🤖" * 20)
    print()
    
    # Verificar si existe config.json
    config_file = "config.json"
    if not os.path.exists(config_file):
        print(f"❌ No se encontró {config_file}")
        print("💡 Ejecuta primero: python3 configure.py")
        return False
    
    # Cargar configuración existente
    try:
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
    except Exception as e:
        print(f"❌ Error leyendo configuración: {e}")
        return False
    
    print("📋 CONFIGURACIÓN DE GEMINI AI")
    print("-" * 40)
    print()
    print("🔑 Para obtener tu API key de Gemini:")
    print("   1. Ve a: https://aistudio.google.com/api-keys")
    print("   2. Crea un nuevo proyecto (si no tienes)")
    print("   3. Haz clic en 'Create API Key'")
    print("   4. Copia la API key generada")
    print()
    
    # Solicitar API key
    current_key = config.get('ai_detection', {}).get('api_key', '')
    if current_key and current_key != 'TU_API_KEY_DE_GEMINI_AQUI':
        print(f"🔑 API key actual: {current_key[:10]}...{current_key[-5:]}")
        change = input("¿Cambiar API key? (y/n) [n]: ").strip().lower()
        if change != 'y':
            print("✅ Manteniendo API key actual")
            enable_ai(config)
            return True
    
    api_key = input("🔑 Introduce tu API key de Gemini: ").strip()
    
    if not api_key:
        print("❌ API key no puede estar vacía")
        return False
    
    if len(api_key) < 20:
        print("⚠️ API key parece muy corta, ¿estás seguro?")
        confirm = input("¿Continuar? (y/n) [n]: ").strip().lower()
        if confirm != 'y':
            return False
    
    # Configurar IA
    if 'ai_detection' not in config:
        config['ai_detection'] = {}
    
    config['ai_detection'].update({
        'enabled': True,
        'provider': 'gemini',
        'api_key': api_key,
        'model': 'gemini-1.5-flash',
        'confidence_threshold': 0.7,
        'analysis_interval': 50
    })
    
    # Configuración avanzada
    print()
    print("⚙️ CONFIGURACIÓN AVANZADA")
    print("-" * 30)
    
    # Modelo
    print("🤖 Modelos disponibles:")
    print("  1. gemini-1.5-flash (rápido, recomendado)")
    print("  2. gemini-1.5-pro (más preciso, más lento)")
    print("  3. gemini-pro (estable)")
    
    model_choice = input("Selecciona modelo (1-3) [1]: ").strip()
    
    models = {
        '1': 'gemini-1.5-flash',
        '2': 'gemini-1.5-pro',
        '3': 'gemini-pro'
    }
    
    selected_model = models.get(model_choice, 'gemini-1.5-flash')
    config['ai_detection']['model'] = selected_model
    
    # Threshold de confianza
    threshold = input("📊 Umbral de confianza (0.0-1.0) [0.7]: ").strip()
    try:
        threshold_val = float(threshold) if threshold else 0.7
        if 0.0 <= threshold_val <= 1.0:
            config['ai_detection']['confidence_threshold'] = threshold_val
        else:
            print("⚠️ Usando valor por defecto 0.7")
    except ValueError:
        print("⚠️ Valor inválido, usando 0.7")
    
    # Intervalo de análisis
    interval = input("⏱️ Caracteres entre análisis [50]: ").strip()
    try:
        interval_val = int(interval) if interval else 50
        if interval_val > 0:
            config['ai_detection']['analysis_interval'] = interval_val
        else:
            print("⚠️ Usando valor por defecto 50")
    except ValueError:
        print("⚠️ Valor inválido, usando 50")
    
    # Guardar configuración
    try:
        with open(config_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
        
        print()
        print("✅ CONFIGURACIÓN GUARDADA EXITOSAMENTE")
        print("=" * 40)
        print(f"🤖 Modelo: {config['ai_detection']['model']}")
        print(f"📊 Confianza: {config['ai_detection']['confidence_threshold']}")
        print(f"⏱️ Intervalo: {config['ai_detection']['analysis_interval']} caracteres")
        print(f"🔑 API Key: {api_key[:10]}...{api_key[-5:]}")
        print()
        
        return True
        
    except Exception as e:
        print(f"❌ Error guardando configuración: {e}")
        return False

def enable_ai(config):
    """🔄 Habilitar IA en configuración existente"""
    if 'ai_detection' in config:
        config['ai_detection']['enabled'] = True
        
        try:
            with open('config.json', 'w', encoding='utf-8') as f:
                json.dump(config, f, indent=2, ensure_ascii=False)
            print("✅ IA habilitada en configuración")
        except Exception as e:
            print(f"❌ Error habilitando IA: {e}")

def test_gemini_connection(api_key: str):
    """🧪 Probar conexión con Gemini"""
    print("\n🧪 Probando conexión con Gemini...")
    
    try:
        import requests
        
        # Test simple con Gemini API - Google AI Studio
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
        
        payload = {
            "contents": [{
                "parts": [{
                    "text": "Responde solo 'OK' si puedes recibir este mensaje."
                }]
            }]
        }
        
        response = requests.post(url, json=payload, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            if 'candidates' in result:
                print("✅ Conexión exitosa con Gemini!")
                return True
            else:
                print("⚠️ Conexión establecida pero respuesta inesperada")
                return False
        elif response.status_code == 400:
            print("❌ API key inválida")
            return False
        elif response.status_code == 429:
            print("⚠️ Límite de API alcanzado")
            return True  # API key es válida
        else:
            print(f"❌ Error de conexión: {response.status_code}")
            return False
            
    except ImportError:
        print("⚠️ requests no instalado, no se puede probar conexión")
        print("💡 Instala: pip install requests")
        return True
    except Exception as e:
        print(f"❌ Error probando conexión: {e}")
        return False

def main():
    """🎯 Función principal"""
    print("🤖 Iniciando configurador de Gemini AI...")
    
    if update_config_with_gemini():
        # Cargar config para probar
        try:
            with open('config.json', 'r') as f:
                config = json.load(f)
            api_key = config.get('ai_detection', {}).get('api_key', '')
            
            if api_key:
                test_connection = input("\n🧪 ¿Probar conexión con Gemini? (y/n) [y]: ").strip().lower()
                if test_connection != 'n':
                    if test_gemini_connection(api_key):
                        print("\n🎉 ¡Todo configurado correctamente!")
                        print("\n🚀 Para ejecutar con IA:")
                        print("   python3 keylogger_pro.py")
                        print("\n📖 El keylogger usará detección híbrida (Regex + IA)")
                    else:
                        print("\n⚠️ Problemas de conexión, verifica tu API key")
                        print("💡 Puedes continuar, se usará solo detección regex")
        except:
            pass
    else:
        print("\n❌ Configuración fallida")
        sys.exit(1)

if __name__ == "__main__":
    main()
