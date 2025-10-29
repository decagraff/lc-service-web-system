# 🐍 LC Service Backend - Python FastAPI

Backend API para el sistema web de cotizaciones LC Service. Construido con FastAPI y Pandas para procesamiento eficiente de datos.

## 🚀 Características

- **FastAPI**: Framework web moderno y rápido
- **Pandas**: Procesamiento avanzado de datos CSV
- **Análisis Estadístico**: Pre-test vs Post-test comparisons
- **API RESTful**: Endpoints para todas las funcionalidades
- **Documentación Automática**: Swagger UI integrado
- **CORS**: Configurado para frontend local

## 📁 Estructura de Archivos

```
python-backend/
├── python_backend.py          # API principal FastAPI
├── requirements.txt           # Dependencias Python
├── lc_service_generator.py    # Generador de datos del sistema
├── analysis_generator.py      # Generador de análisis estadístico
├── lc_service_data/          # Datos del sistema (generados)
│   ├── quotations.csv
│   ├── clients.csv
│   ├── companies.csv
│   ├── products.csv
│   └── product_quotation.csv
├── analysis_data/            # Datos de análisis (generados)
│   ├── pre_test_tiempo.csv
│   ├── post_test_tiempo.csv
│   ├── pre_test_aceptacion.csv
│   ├── post_test_aceptacion.csv
│   ├── resumen_tiempo.csv
│   └── resumen_aceptacion.csv
└── README_backend.md         # Este archivo
```

## 🛠️ Instalación

### 1. Crear Entorno Virtual
```bash
# Crear entorno virtual
python -m venv lc_service_BE_env

# Activar entorno virtual
# En Windows PowerShell:
.\lc_service_BE_env\Scripts\Activate.ps1

# En Windows CMD:
lc_service_BE_env\Scripts\activate.bat

# En Linux/Mac:
source lc_service_BE_env/bin/activate
```

### 2. Instalar Dependencias
```bash
pip install -r requirements.txt
```

### 3. Generar Datos de Ejemplo
```bash
# Generar datos del sistema (5 tablas CSV)
python lc_service_generator.py

# Generar datos de análisis (4 tablas CSV)
python analysis_generator.py
```

### 4. Iniciar Servidor
```bash
# Modo desarrollo
uvicorn python_backend:app --host 127.0.0.1 --port 3001 --reload

# Modo producción
uvicorn python_backend:app --host 127.0.0.1 --port 3001
```

## 🌐 Endpoints API

### Sistema Principal
- `GET /api/system/quotations` - Obtener cotizaciones
- `GET /api/system/clients` - Obtener clientes
- `GET /api/system/companies` - Obtener empresas
- `GET /api/system/products` - Obtener productos
- `GET /api/system/product-quotations` - Obtener productos por cotización

### Análisis Estadístico
- `GET /api/analysis/pre-test-tiempo` - Datos pre-test tiempo
- `GET /api/analysis/post-test-tiempo` - Datos post-test tiempo
- `GET /api/analysis/pre-test-aceptacion` - Datos pre-test aceptación
- `GET /api/analysis/post-test-aceptacion` - Datos post-test aceptación

### Estadísticas y Reportes
- `GET /api/stats/dashboard` - Estadísticas del dashboard
- `GET /api/stats/analysis-comparison` - Comparación pre/post test
- `GET /api/export/csv/{table_name}` - Exportar tabla como CSV

### Documentación
- `GET /docs` - Documentación Swagger UI
- `GET /redoc` - Documentación ReDoc

## 📊 Generadores de Datos

### lc_service_generator.py
Genera datos realistas del sistema de cotizaciones:

- **quotations.csv**: 200 cotizaciones con fechas, montos y estados
- **clients.csv**: 100 clientes individuales
- **companies.csv**: 50 empresas con datos comerciales
- **products.csv**: 80 productos gastronómicos con precios
- **product_quotation.csv**: Relaciones producto-cotización

```bash
python lc_service_generator.py
```

### analysis_generator.py
Genera datos para análisis estadístico:

- **pre_test_tiempo.csv**: 20 registros pre-implementación
- **post_test_tiempo.csv**: 20 registros post-implementación
- **pre_test_aceptacion.csv**: 20 registros de aceptación antes
- **post_test_aceptacion.csv**: 20 registros de aceptación después

```bash
python analysis_generator.py
```

## 🔧 Configuración

### Variables de Entorno
El backend utiliza configuración por defecto, pero puedes customizar:

```python
# En python_backend.py
CORS_ORIGINS = ["http://localhost:3000"]  # Frontend URL
HOST = "127.0.0.1"
PORT = 3001
```

### CORS
Configurado para permitir requests desde:
- `http://localhost:3000` (Frontend development)
- `http://127.0.0.1:3000` (Frontend local)

## 📈 Funciones de Análisis

### Procesamiento de Datos
- **df_to_json_safe()**: Conversión segura DataFrame a JSON
- **convert_numpy_types()**: Conversión de tipos NumPy a Python nativo
- **calculate_dashboard_stats()**: Cálculo de estadísticas del dashboard
- **calculate_analysis_comparison()**: Comparación pre/post test

### Estadísticas Calculadas
- **Tiempo promedio**: Media, mín, máx de tiempos de proceso
- **Tasa de aceptación**: Porcentajes y conteos
- **Mejoras**: Cálculo de porcentajes de mejora
- **Tendencias**: Análisis temporal de datos

## 🐛 Troubleshooting

### Error: ModuleNotFoundError
```bash
# Asegúrate de que el entorno virtual esté activado
.\lc_service_BE_env\Scripts\Activate.ps1

# Reinstala las dependencias
pip install -r requirements.txt
```

### Error: Port already in use
```bash
# Encuentra el proceso usando el puerto 3001
netstat -ano | findstr :3001

# Mata el proceso (Windows)
taskkill /PID [PID_NUMBER] /F

# O usa otro puerto
uvicorn python_backend:app --host 127.0.0.1 --port 3002
```

### Error: CSV files not found
```bash
# Genera los datos primero
python lc_service_generator.py
python analysis_generator.py
```

## 🔍 Logs y Debug

### Habilitar Logs Detallados
```bash
uvicorn python_backend:app --host 127.0.0.1 --port 3001 --log-level debug
```

### Verificar Estado del Servidor
```bash
curl http://127.0.0.1:3001/docs
```

## 📝 Dependencias Principales

- **fastapi==0.104.1**: Framework web
- **uvicorn==0.24.0**: Servidor ASGI
- **pandas==2.1.3**: Manipulación de datos
- **numpy==1.25.2**: Computación numérica
- **python-multipart==0.0.6**: Manejo de formularios

## 🤝 Desarrollo

### Agregar Nuevos Endpoints
```python
@app.get("/api/nuevo-endpoint")
async def nuevo_endpoint():
    return {"message": "Nuevo endpoint"}
```

### Modificar Datos
Los datos se regeneran ejecutando los scripts generadores. Para datos persistentes, considera usar una base de datos.

---

## 📞 Soporte

Para problemas o preguntas:
1. Verifica que el entorno virtual esté activado
2. Revisa los logs del servidor
3. Consulta la documentación en `/docs`
4. Revisa los issues en GitHub
