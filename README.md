# 📚 Directorio de Aprendices con JSON

Bienvenido al proyecto **Directorio de Aprendices**, una aplicación sencilla para gestionar información de aprendices utilizando archivos JSON y la librería `rich` para mostrar tablas bonitas en consola.

---

## 🧩 Librerías utilizadas

- **rich**: Permite mostrar información en consola de forma atractiva, como tablas y colores.
- **pytest**: Herramienta para ejecutar pruebas unitarias y verificar la funcionalidad del código.

---

## 🚀 ¿Cómo funciona?

Este proyecto permite:
- Crea aprendices
- Leer aprendices
- Actualizar aprendices
- Eliminar aprendices
- Guardar y cargar datos en formato JSON

---

## 🛠️ Instalación y ejecución

### 1. Clona el repositorio

```bash
git clone <URL-del-repositorio>
cd directorio_aprendices_json
```

### 2. Crea el entorno virtual con uv

```bash
uv venv
```

### 3. Instala las dependencias principales

```bash
uv pip install rich pytest
```

---

## ▶️ Ejecutar el programa principal

Para iniciar el directorio de aprendices y ver la información en consola, ejecuta:

```bash
python directorio_aprendices_json.py
```

---

## 🧪 Pruebas unitarias

Ejecuta las pruebas con pytest:

```bash
pytest
```

---

## 📄 Ejemplo de uso

```python
from directorio_aprendices_json import Aprendiz, DirectorioAprendices

directorio = DirectorioAprendices()
nuevo = Aprendiz("Ana", "Lopez", "Calle 1", "123456", "1001")
directorio.crear_aprendiz(nuevo)
directorio.mostrar_aprendices()
```

---

## 👤 Autor

**Andres Felipe Gonzalez Pedraza**

---

## 📄 Licencia

Este proyecto es de uso educativo.
