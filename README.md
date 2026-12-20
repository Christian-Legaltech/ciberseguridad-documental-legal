# 🔐 Ciberseguridad Documental Legal: Limpiador de Metadatos y Cifrado PDF

Herramienta de prevención de fugas de información (**DLP**) desarrollada en **Python** para **despachos de abogados, notarías, gestorías y asesorías jurídicas**. Elimina metadatos ocultos en documentos Word () y PDF () antes de su envío externo y aplica cifrado fuerte (**AES-256**) con contraseña.

## 🎯 Riesgo de Seguridad que Resuelve
El envío de borradores de contratos, escritos judiciales o nóminas sin limpiar sus metadatos internos puede exponer información confidencial (nombres de autores, rutas de servidores internos, comentarios de negociación o historial de revisiones). Asimismo, el envío de documentación sensible sin cifrar compromete el **secreto profesional** y el **artículo 32 del RGPD** (seguridad del tratamiento).

## ✨ Funcionalidades Principales
* **Limpieza integral de metadatos en Word (`.docx`):** Borra autor, último editor, empresa, categoría, palabras clave y comentarios ocultos del documento.
* **Saneamiento y cifrado AES-256 en PDF (`.pdf`):** Elimina la huella de software y autoría del PDF y permite proteger el archivo con contraseña única antes de enviarlo por correo electrónico.
* **100 % Local, Gratuito y Multiplataforma:** Ejecución offline (sin subida de documentos a servidores externos) compatible con **macOS** y **Windows**.

## 🛠️ Tecnologías Utilizadas
* **Python 3** (`pathlib`)
* **python-docx** (gestión y limpieza de propiedades internas en Word)
* **pypdf & cryptography** (manipulación de metadatos y cifrado AES-256 en PDF)

## 🚀 Instalación y Uso (macOS y Windows)

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Christian-Legaltech/ciberseguridad-documental-legal.git
   cd ciberseguridad-documental-legal
   ```

2. **Crear y activar entorno virtual:**
   * **macOS:** `python3 -m venv venv && source venv/bin/activate`
   * **Windows:** `python -m venv venv && .\venv\Scripts\Activate.ps1`

3. **Instalar dependencias y ejecutar:**
   ```bash
   pip install -r requirements.txt
   python seguridad_documental.py
   ```
