#!/usr/bin/env python3
"""
🔑 RENOVADOR DE API KEY GEMINI
Actualiza tu API key fácilmente
"""

import json
import os
import requests

def test_gemini_api(api_key, model_name="gemini-2.0-flash-exp"):
    """🧪 Probar API key de Gemini"""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent"
    
    headers = {
        "Content-Type": "application/json"
    }
    
    data = {
        "contents": [
            {
                "parts": [
                    {
                        "text": "Test: ¿Esta API key funciona? Responde solo 'SÍ'"
                    }
                ]
            }
        ]
    }
    
    try:
        response = requests.post(
            f"{url}?key={api_key}", 
            headers=headers, 
            json=data, 
            timeout=10
        )
        
        if response.status_code == 200:
            return True, "✅ API key válida"
        elif response.status_code == 400:
            return False, "❌ API key inválida o expirada"
        elif response.status_code == 429:
            return False, "⚠️ Límite de cuota excedido"
        else:
            return False, f"❌ Error {response.status_code}: {response.text}"
            
    except Exception as e:
        return False, f"❌ Error de conexión: {e}"

def update_api_key():
    """🔄 Actualizar API key"""
    print("🔑 RENOVADOR DE API KEY GEMINI")
    print("=" * 40)
    print()
    
    # Leer configuración actual
    config_path = "config.json"
    config = {}
    
    if os.path.exists(config_path):
        try:
            with open(config_path, 'r') as f:
                config = json.load(f)
            print(f"📋 Configuración actual encontrada")
            current_key = config.get('gemini_api_key', 'No configurada')
            print(f"🔑 API key actual: {current_key[:20]}...{current_key[-4:] if len(current_key) > 24 else current_key}")
        except Exception as e:
            print(f"⚠️ Error leyendo config: {e}")
    else:
        print("📋 No se encontró configuración, creando nueva...")
    
    print()
    print("🌐 Para obtener una nueva API key:")
    print("   1. Ve a: https://aistudio.google.com/api-keys")
    print("   2. Inicia sesión con tu cuenta Google")
    print("   3. Crea una nueva API key")
    print("   4. Copia la key completa")
    print()
    
    # Solicitar nueva API key
    while True:
        new_api_key = input("🔑 Pega tu nueva API key: ").strip()
        
        if not new_api_key:
            print("❌ API key vacía, intenta de nuevo")
            continue
        
        if len(new_api_key) < 30:
            print("❌ API key muy corta, verifica que sea completa")
            continue
        
        print("🧪 Probando nueva API key...")
        is_valid, message = test_gemini_api(new_api_key)
        print(message)
        
        if is_valid:
            break
        else:
            retry = input("🔄 ¿Intentar con otra key? (s/n): ").lower()
            if retry != 's':
                print("❌ Cancelado")
                return
    
    # Actualizar configuración
    config.update({
        "gemini_api_key": new_api_key,
        "gemini_model": "gemini-2.0-flash-exp",
        "ai_detection_enabled": True
    })
    
    try:
        with open(config_path, 'w') as f:
            json.dump(config, f, indent=2)
        
        print()
        print("✅ API key actualizada exitosamente!")
        print("🔥 Ahora el keylogger usará IA + regex para detectar datos sensibles")
        print()
        print("🚀 Para probar la detección mejorada:")
        print("   python3 test_interactive.py")
        print("   python3 keylogger_pro.py")
        
    except Exception as e:
        print(f"❌ Error guardando configuración: {e}")

def check_current_status():
    """📊 Verificar estado actual"""
    print("📊 ESTADO ACTUAL DEL SISTEMA")
    print("=" * 40)
    
    config_path = "config.json"
    
    if not os.path.exists(config_path):
        print("❌ No se encontró config.json")
        return
    
    try:
        with open(config_path, 'r') as f:
            config = json.load(f)
        
        api_key = config.get('gemini_api_key')
        model = config.get('gemini_model')
        enabled = config.get('ai_detection_enabled', False)
        
        print(f"🔑 API key: {'✅ Configurada' if api_key else '❌ No configurada'}")
        print(f"🤖 Modelo: {model if model else '❌ No configurado'}")
        print(f"🔛 IA habilitada: {'✅ Sí' if enabled else '❌ No'}")
        
        if api_key:
            print(f"🧪 Probando API key actual...")
            is_valid, message = test_gemini_api(api_key, model)
            print(f"📡 Estado: {message}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    print("🔑 GESTIÓN DE API KEY GEMINI")
    print("=" * 40)
    print("1. Verificar estado actual")
    print("2. Actualizar API key")
    print()
    
    choice = input("Elige opción (1-2): ").strip()
    
    if choice == "1":
        check_current_status()
    elif choice == "2":
        update_api_key()
    else:
        print("🚀 Verificando estado...")
        check_current_status()
