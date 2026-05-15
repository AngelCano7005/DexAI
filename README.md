# 🦉 DexAI

**DexAI** es una aplicación web construida con Django que utiliza Inteligencia Artificial (TensorFlow/MobileNetV2) para identificar especies de aves a partir de fotografías.

![Django](https://img.shields.io/badge/Django-4.2-green)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15-orange)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Características

- 🔍 **Identificación IA**: Sube una foto y obtén la especie de ave identificada con porcentaje de confianza.
- 🏆 **Top 5 predicciones**: Visualiza las 5 especies más probables.
- 📝 **Feedback del usuario**: Corrige la predicción para mejorar el modelo futuro.
- 📱 **Responsive**: Interfaz adaptada para móvil y escritorio.
- 🐳 **Docker ready**: Incluye Dockerfile y docker-compose para despliegue fácil.
- ☁️ **Codespaces**: Configurado para abrir y ejecutar directamente en GitHub Codespaces.

---

## 🚀 Inicio Rápido

### Opción 1: GitHub Codespaces (Recomendado)

1. Haz clic en **"<> Code"** → **"Codespaces"** → **"Create codespace on main"**
2. Espera a que se instale el entorno (instalará dependencias y ejecutará migraciones automáticamente).
3. Abre el puerto **8000** en el panel "Ports".
4. ¡Listo! La app estará corriendo.

### Opción 2: Local

```bash
# Clonar repositorio
git clone https://github.com/tu-usuario/dexai.git
cd dexai

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno (opcional)
cp .env.example .env

# Base de datos
python manage.py makemigrations
python manage.py migrate

# Crear superusuario (opcional)
python manage.py createsuperuser

# Ejecutar servidor
python manage.py runserver
```

Abre [http://127.0.0.1:8000](http://127.0.0.1:8000)

### Opción 3: Docker

```bash
docker-compose up --build
```

Abre [http://localhost:8000](http://localhost:8000)

---

## 📁 Estructura del Proyecto

```
dexai/
├── dexai/                 # Configuración principal Django
├── birds/                 # App de identificación de aves
│   ├── ai_predictor.py    # Motor de IA (TensorFlow)
│   ├── models.py          # Modelos de datos
│   ├── views.py           # Lógica de vistas
│   └── templates/         # HTML templates
├── media/                 # Imágenes subidas por usuarios
├── static/                # Archivos estáticos
├── .devcontainer/         # Configuración GitHub Codespaces
├── .github/workflows/      # CI/CD con GitHub Actions
├── Dockerfile             # Containerización
├── docker-compose.yml     # Orquestación Docker
└── requirements.txt       # Dependencias Python
```

---

## 🤖 Sobre el Modelo de IA

Por defecto, DexAI usa **MobileNetV2** pre-entrenado en ImageNet como modelo base. Para obtener mejores resultados con aves específicas:

1. Entrena un modelo con datasets como [CUB-200-2011](http://www.vision.caltech.edu/datasets/cub_200_2011/) o [iNaturalist](https://www.inaturalist.org/).
2. Guarda el modelo como `birds/ai_models/bird_model.h5`.
3. Actualiza `birds/ai_models/classes.txt` con las especies de tu dataset.

---

## 🔧 Variables de Entorno

| Variable | Descripción | Default |
|----------|-------------|---------|
| `DEBUG` | Modo debug | `True` |
| `SECRET_KEY` | Clave secreta Django | *(dev key)* |
| `ALLOWED_HOSTS` | Hosts permitidos | `*` |

Copia `.env.example` a `.env` y modifica según necesites.

---

## 🧪 Testing & CI

El proyecto incluye un workflow de GitHub Actions que:
- Verifica migraciones pendientes
- Ejecuta `manage.py check`
- Corre tests en Python 3.10 y 3.11

Para ejecutar tests localmente:
```bash
python manage.py test
```

---

## 📝 Licencia

Este proyecto está bajo licencia MIT. Ver archivo `LICENSE` para más detalles.

---

## 🙋‍♂️ Contribuir

1. Fork el repositorio
2. Crea una rama (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'Agrega nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

---

<p align="center">Hecho con ❤️ y 🧠 por el equipo DexAI</p>
