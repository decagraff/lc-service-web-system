# 🍴 LC Service Web System

Sistema web completo para gestión de cotizaciones de equipos gastronómicos con análisis estadístico pre/post implementación.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Node.js](https://img.shields.io/badge/Node.js-16+-green.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-red.svg)
![Express](https://img.shields.io/badge/Express-4.18+-yellow.svg)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)

## 📋 Descripción

LC Service Web System es una aplicación completa que automatiza el proceso de cotizaciones para una empresa de equipos gastronómicos. El sistema incluye:

- **🏢 Sistema de Gestión**: Manejo de cotizaciones, clientes, productos y empresas
- **📊 Dashboard Analítico**: Visualizaciones en tiempo real con Chart.js
- **📈 Análisis Estadístico**: Comparación pre-test vs post-test de implementación
- **📄 Reportes PDF**: Generación automática de reportes con gráficos incluidos

## 🏗️ Arquitectura del Sistema

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │    Backend      │    │   Datos         │
│   Node.js       │◄──►│   Python        │◄──►│   CSV Files     │
│   Express       │    │   FastAPI       │    │   Pandas        │
│   Bootstrap     │    │   Pandas        │    │                 │
│   Chart.js      │    │   NumPy         │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## ✨ Características Principales

### 🎯 Funcionalidades del Sistema
- ✅ **Gestión de Cotizaciones**: CRUD completo con seguimiento de estado
- ✅ **Base de Clientes**: Manejo de clientes individuales y empresariales  
- ✅ **Catálogo de Productos**: Inventario de equipos gastronómicos
- ✅ **Dashboard en Tiempo Real**: Métricas y KPIs visuales
- ✅ **Análisis Comparativo**: Pre-test vs Post-test con estadísticas

### 📊 Análisis y Reportes
- ✅ **Reducción de Tiempo**: Medición de eficiencia operativa
- ✅ **Tasa de Aceptación**: Análisis de efectividad comercial
- ✅ **Exportación de Datos**: CSV, JSON y gráficos PNG
- ✅ **Reportes PDF**: Documentos profesionales con gráficos integrados

### 🎨 Interfaz de Usuario
- ✅ **Responsive Design**: Compatible con móviles y desktop
- ✅ **4 Páginas Principales**: Dashboard, Sistema, Análisis, Resultados
- ✅ **Gráficos Interactivos**: Chart.js con múltiples tipos de visualización
- ✅ **Exportación Visual**: Descarga directa de gráficos como imágenes

## 🚀 Instalación y Configuración

### Prerrequisitos
- Python 3.8+ 
- Node.js 16+
- Git

### 1️⃣ Clonar el Repositorio
```bash
git clone https://github.com/decagraff/lc-service-web-system.git
cd lc-service-web-system
```

### 2️⃣ Configurar Backend Python
```bash
cd python-backend

# Crear entorno virtual
python -m venv lc_service_BE_env

# Activar entorno virtual
# En Windows:
.\lc_service_BE_env\Scripts\Activate.ps1
# En Linux/Mac:
source lc_service_BE_env/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Generar datos de ejemplo
python lc_service_generator.py
python analysis_generator.py

# Iniciar servidor backend
uvicorn python_backend:app --host 127.0.0.1 --port 3001
```

### 3️⃣ Configurar Frontend Node.js
```bash
cd ../node-frontend

# Instalar dependencias
npm install

# Iniciar servidor de desarrollo
npm run dev
```

### 4️⃣ Acceder al Sistema
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:3001
- **Documentación API**: http://localhost:3001/docs

## 📁 Estructura del Proyecto

```
lc-service-web-system/
├── 📄 README.md
├── 🐍 python-backend/
│   ├── 🔧 python_backend.py          # API principal FastAPI
│   ├── 📋 requirements.txt           # Dependencias Python
│   ├── 🔄 lc_service_generator.py    # Generador de datos del sistema
│   ├── 📊 analysis_generator.py      # Generador de análisis estadístico
│   ├── 📁 lc_service_data/           # Datos del sistema (CSV)
│   ├── 📁 analysis_data/             # Datos de análisis (CSV)
│   └── 📖 README_backend.md          # Documentación del backend
└── 🌐 node-frontend/
    ├── 🔧 server.js                  # Servidor Express
    ├── 📋 package.json               # Dependencias Node.js
    └── 📁 public/
        ├── 🏠 index.html             # Dashboard principal
        ├── 🏢 sistema.html           # Gestión del sistema
        ├── 📈 analisis.html          # Análisis estadístico
        ├── 📊 resultados.html        # Resultados y reportes
        ├── 🎨 styles.css             # Estilos globales
        ├── ⚡ dashboard.js           # Lógica del dashboard
        ├── 🔧 sistema.js             # Lógica del sistema
        ├── 📊 analisis.js            # Lógica del análisis
        └── 📈 resultados.js          # Lógica de resultados
```

## 🖥️ Capturas de Pantalla

### Dashboard Principal
- Métricas en tiempo real
- Gráficos de tendencias
- KPIs principales

### Sistema de Gestión
- Tablas interactivas
- Funciones CRUD
- Filtros y búsqueda

### Análisis Estadístico
- Comparación pre/post test
- Tablas de datos
- Exportación

### Resultados y Reportes
- Gráficos comparativos
- Métricas de mejora
- Generación de PDF

## 🛠️ Tecnologías Utilizadas

### Backend
- **Python 3.8+**: Lenguaje principal
- **FastAPI**: Framework web moderno y rápido
- **Pandas**: Manipulación y análisis de datos
- **NumPy**: Computación numérica
- **Uvicorn**: Servidor ASGI

### Frontend
- **Node.js**: Runtime de JavaScript
- **Express.js**: Framework web minimalista
- **Bootstrap 5.3**: Framework CSS responsivo
- **Chart.js 4.5**: Librería de gráficos interactivos
- **Font Awesome**: Iconografía

### Datos
- **CSV Files**: Almacenamiento de datos
- **JSON**: Intercambio de datos API
- **Pandas DataFrames**: Procesamiento de datos

## 📊 Casos de Uso

### 1. Empresa de Equipos Gastronómicos
- Gestión de cotizaciones de cocinas industriales
- Seguimiento de clientes y prospectos
- Análisis de efectividad de ventas

### 2. Análisis de Implementación
- Medición de impacto de sistema web vs proceso manual
- Comparación de tiempos de proceso
- Evaluación de tasas de aceptación

### 3. Reportes Ejecutivos
- Dashboards para gerencia
- Reportes automatizados
- Métricas de ROI

## 🔄 Flujo de Trabajo

1. **Generación de Datos**: Scripts Python crean datos realistas
2. **Análisis Estadístico**: Comparación pre/post implementación
3. **Visualización**: Dashboards interactivos y gráficos
4. **Reportes**: Exportación y generación de PDFs

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.

## 👥 Autor

**LC Service Development Team**

- GitHub: [@decagraff](https://github.com/decagraff)
- Proyecto: [lc-service-web-system](https://github.com/decagraff/lc-service-web-system)

## 🙏 Agradecimientos

- Chart.js por la excelente librería de gráficos
- Bootstrap por el framework CSS
- FastAPI por el framework backend moderno
- La comunidad Python y Node.js por las herramientas

---

⭐ **¡Dale una estrella al repositorio si te ha sido útil!** ⭐
