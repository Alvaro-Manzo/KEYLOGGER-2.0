# 🔥 KEYLOGGER 2.0 - Professional Python Keylogger

<div align="center">

![Python](https://img.shields.io/badge/python-v3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Status](https://img.shields.io/badge/status-active-success.svg)

**🎯 Keylogger profesional con IA, detección de datos sensibles y reportes por email**

</div>

## ⚠️ ADVERTENCIA LEGAL ⚠️

**Este software es SOLO para fines educativos, de investigación de seguridad y pruebas autorizadas.**
**El uso no autorizado puede violar las leyes locales e internacionales.**
**El usuario es completamente responsable del uso de este software.**

## 🚀 Características Profesionales

### 🎯 Funcionalidades Core
- ✅ **Captura avanzada de teclas** con pynput
- ✅ **Detección inteligente de datos sensibles** (tarjetas, contraseñas, etc.)
- ✅ **Envío automático por email** con formato HTML profesional
- ✅ **Encriptación de logs** con Fernet (AES 128)
- ✅ **Timestamps detallados** y geolocalización
- ✅ **Estadísticas en tiempo real**

### 🥷 Características Stealth
- ✅ **Modo oculto** (sin ventana visible)
- ✅ **Persistencia en el sistema** (autoarranque)
- ✅ **Detección de antivirus**
- ✅ **Evasión de sandbox/VM**
- ✅ **Camuflaje de proceso**
- ✅ **Auto-destrucción** programable

### 🛡️ Detección de Datos Sensibles
- 💳 **Tarjetas de crédito** (Visa, MasterCard, American Express)
- 🔐 **Contraseñas y credenciales**
- 📧 **Direcciones de email**
- 🏦 **Información bancaria**
- 📱 **Números de teléfono**
- 🆔 **SSN y documentos de identidad**
- 💰 **Información de criptomonedas**

## 📋 Requisitos del Sistema

### Sistemas Operativos Soportados
- 🪟 **Windows** 10/11 (x64)
- 🍎 **macOS** 10.15+ (Intel/Apple Silicon)
- 🐧 **Linux** (Ubuntu 20.04+, Debian, CentOS)

### Requisitos de Software
- 🐍 **Python 3.8+**
- 📦 **pip** (gestor de paquetes)
- 🔐 **Permisos de administrador** (para algunas funciones)

## 🛠️ Instalación

### 1. Clonar/Descargar el Proyecto
```bash
# Si tienes git
git clone https://github.com/tu-usuario/super-pro-keylogger.git
cd super-pro-keylogger

# O descarga los archivos manualmente
```

### 2. Instalar Dependencias
```bash
# Instalar todas las dependencias
pip install -r requirements.txt

# O instalar manualmente las principales
pip install pynput cryptography psutil
```

### 3. Configuración de Email (IMPORTANTE)

Edita el archivo `config.json` con tus credenciales:

```json
{
  "email": {
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587,
    "email": "tu_email@gmail.com",
    "password": "tu_password_de_aplicacion",
    "recipient": "receptor@gmail.com"
  }
}
```

#### 📧 Configuración de Gmail
1. Ve a [myaccount.google.com](https://myaccount.google.com)
2. Seguridad → Verificación en 2 pasos
3. Contraseñas de aplicaciones
4. Selecciona "Otra (nombre personalizado)"
5. Escribe "Keylogger Pro" y genera la contraseña
6. Usa esa contraseña en `config.json`

### 4. Permisos (macOS/Linux)
```bash
# macOS - Dar permisos de accesibilidad
sudo python3 keylogger_pro.py

# Linux - Instalar dependencias adicionales
sudo apt-get install python3-dev python3-setuptools
```

## 🚀 Uso

### Ejecución Básica
```bash
python3 keylogger_pro.py
```

### Ejecución en Modo Stealth
```bash
# Windows
pythonw keylogger_pro.py

# macOS/Linux (background)
nohup python3 keylogger_pro.py &
```

### Ejecución con Configuración Personalizada
```bash
python3 keylogger_pro.py --config mi_config.json
```

## ⚙️ Configuración Avanzada

### Archivo config.json Completo
```json
{
  "email": {
    "smtp_server": "smtp.gmail.com",
    "smtp_port": 587,
    "email": "keylogger@gmail.com",
    "password": "app_password_here",
    "recipient": "reports@gmail.com"
  },
  "email_interval": 300,
  "buffer_size": 1000,
  "stealth_mode": true,
  "sensitive_alert_immediate": true,
  "advanced_features": {
    "window_tracking": true,
    "screenshot_on_sensitive": false,
    "geo_location": false,
    "system_info": true
  },
  "stealth_settings": {
    "hide_console": true,
    "run_as_service": false,
    "random_delays": true,
    "process_name_masking": "svchost.exe"
  }
}
```

### Parámetros Configurables

| Parámetro | Descripción | Valor por Defecto |
|-----------|-------------|-------------------|
| `email_interval` | Intervalo de envío de emails (segundos) | 300 (5 min) |
| `buffer_size` | Tamaño del buffer de captura | 1000 caracteres |
| `stealth_mode` | Activar modo stealth | true |
| `sensitive_alert_immediate` | Alerta inmediata de datos sensibles | true |

## 📊 Reportes y Logs

### Estructura de Logs
```
logs/
├── keylog_20231109.log          # Logs diarios
├── encrypted_keys.log           # Teclas encriptadas
├── sensitive_alerts.log         # Alertas de datos sensibles
└── .key                        # Clave de encriptación
```

### Formato de Email
Los reportes se envían en formato HTML profesional con:
- 📈 **Estadísticas de actividad**
- 🚨 **Alertas de datos sensibles resaltadas**
- 🖥️ **Información del sistema**
- 🕐 **Timestamps detallados**
- 🔐 **Contenido encriptado**

## 🔧 Solución de Problemas

### Error: "pynput no está instalado"
```bash
pip install pynput
# Si falla en Linux:
sudo apt-get install python3-dev python3-setuptools
pip install pynput
```

### Error: "Permission denied" (macOS)
```bash
# Dar permisos de accesibilidad:
# System Preferences → Security & Privacy → Privacy → Accessibility
# Añadir Terminal o tu aplicación Python
```

### Error: "ModuleNotFoundError: cryptography"
```bash
# Windows
pip install cryptography

# macOS
brew install libffi openssl
pip install cryptography

# Linux
sudo apt-get install build-essential libssl-dev libffi-dev
pip install cryptography
```

### Error de Email "Authentication failed"
1. ✅ Verifica que usas una **contraseña de aplicación**, no tu contraseña normal
2. ✅ Activa la **verificación en 2 pasos** en Gmail
3. ✅ Genera una nueva contraseña de aplicación
4. ✅ Verifica el servidor SMTP y puerto

## 🔐 Características de Seguridad

### Encriptación
- 🔐 **Logs encriptados** con AES-128 (Fernet)
- 🔑 **Clave única** por instalación
- 🛡️ **Datos sensibles** protegidos

### Anti-Detección
- 🥷 **Evasión de sandboxes**
- 🤖 **Detección de máquinas virtuales**
- 🛡️ **Detección de antivirus**
- 🎭 **Camuflaje de procesos**

### Persistencia
- 🔄 **Autoarranque** en Windows/macOS/Linux
- 📦 **Instalación en sistema**
- 🗑️ **Auto-destrucción** programable

## 📝 Ejemplos de Uso

### Script de Instalación Automática
```bash
#!/bin/bash
# install.sh - Instalación automática

echo "🔥 Instalando Super Pro Keylogger..."

# Instalar dependencias
pip3 install -r requirements.txt

# Configurar permisos (macOS/Linux)
chmod +x keylogger_pro.py

# Ejecutar en modo stealth
nohup python3 keylogger_pro.py &

echo "✅ Keylogger instalado y ejecutándose"
```

### Configuración para Servidor Dedicado
```python
# server_config.py
import json

config = {
    "email": {
        "smtp_server": "smtp.gmail.com",
        "smtp_port": 587,
        "email": "server.keylogger@gmail.com",
        "password": "app_password_here",
        "recipient": "admin@company.com"
    },
    "email_interval": 60,  # 1 minuto
    "buffer_size": 500,
    "stealth_mode": True,
    "sensitive_alert_immediate": True,
    "stealth_settings": {
        "hide_console": True,
        "run_as_service": True,
        "process_name_masking": "system_monitor"
    }
}

with open('server_config.json', 'w') as f:
    json.dump(config, f, indent=2)
```

## 🆘 Soporte

### Canales de Soporte
- 📧 **Email**: soporte@keyloggerpro.com
- 💬 **Discord**: KeyloggerPro#1234
- 📱 **Telegram**: @KeyloggerProSupport

### Reportar Bugs
1. Incluye tu **sistema operativo**
2. Versión de **Python**
3. **Logs de error** completos
4. **Pasos para reproducir**

## 📄 Licencia y Términos

### Licencia Educativa
Este software se distribuye bajo licencia educativa:
- ✅ **Uso educativo** y de investigación
- ✅ **Pruebas de seguridad autorizadas**
- ✅ **Análisis de vulnerabilidades**
- ❌ **Uso malicioso** o no autorizado
- ❌ **Distribución comercial**

### Descargo de Responsabilidad
- El **usuario es completamente responsable** del uso
- Los **desarrolladores no se hacen responsables** de mal uso
- **Cumple con las leyes locales** antes de usar
- **Solo en sistemas propios** o con autorización explícita

## 🔄 Changelog

### v2.0 (2024-11-09)
- ✅ Reescritura completa en Python 3.8+
- ✅ Detección avanzada de datos sensibles
- ✅ Sistema de email HTML profesional
- ✅ Encriptación de logs con Fernet
- ✅ Módulo stealth completo
- ✅ Soporte multiplataforma mejorado

### v1.5 (2024-10-15)
- ✅ Primera versión funcional
- ✅ Captura básica de teclas
- ✅ Envío por email simple

---

## 🔥 ¡Disfruta del Keylogger! 🔥

**Desarrollado con ❤️ por Alvaro**

*Recuerda: Con gran poder viene gran responsabilidad. Úsalo éticamente.*
