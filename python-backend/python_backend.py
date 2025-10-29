#!/usr/bin/env python3
"""
LC Service - Python Backend API (Fixed Version)
FastAPI server para servir datos del sistema de cotizaciones

Endpoints:
- /api/system/* - Datos del sistema (7 tablas)
- /api/analysis/* - Datos de análisis (4 tablas)
- /api/stats/* - Estadísticas y gráficos
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import pandas as pd
import numpy as np
import json
import os
from datetime import datetime
from typing import List, Dict, Any
import uvicorn

app = FastAPI(
    title="LC Service API",
    description="API para sistema de cotizaciones de equipos gastronómicos",
    version="1.0.0"
)

# Configurar CORS para permitir requests desde el frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configuración de rutas de datos
SYSTEM_DATA_DIR = "lc_service_data"
ANALYSIS_DATA_DIR = "analysis_data"

class DataLoader:
    def __init__(self):
        self.system_data = {}
        self.analysis_data = {}
        self.load_all_data()
    
    def load_csv_safe(self, filepath: str) -> pd.DataFrame:
        """Cargar CSV con manejo de errores"""
        try:
            if os.path.exists(filepath):
                return pd.read_csv(filepath)
            else:
                print(f"⚠️ Archivo no encontrado: {filepath}")
                return pd.DataFrame()
        except Exception as e:
            print(f"❌ Error cargando {filepath}: {e}")
            return pd.DataFrame()
    
    def load_all_data(self):
        """Cargar todos los CSVs del sistema y análisis"""
        print("📂 Cargando datos del sistema...")
        
        # Datos del sistema
        system_files = [
            'users', 'companies', 'clients', 'categories', 
            'products', 'quotations', 'product_quotation'
        ]
        
        for file in system_files:
            filepath = f"{SYSTEM_DATA_DIR}/{file}.csv"
            self.system_data[file] = self.load_csv_safe(filepath)
            print(f"   ✅ {file}.csv - {len(self.system_data[file])} registros")
        
        # Datos de análisis
        analysis_files = [
            'pre_test_tiempo', 'post_test_tiempo',
            'pre_test_aceptacion', 'post_test_aceptacion',
            'resumen_tiempo', 'resumen_aceptacion'
        ]
        
        if os.path.exists(ANALYSIS_DATA_DIR):
            print("📊 Cargando datos de análisis...")
            for file in analysis_files:
                filepath = f"{ANALYSIS_DATA_DIR}/{file}.csv"
                self.analysis_data[file] = self.load_csv_safe(filepath)
                if not self.analysis_data[file].empty:
                    print(f"   ✅ {file}.csv - {len(self.analysis_data[file])} registros")
        else:
            print("⚠️ Carpeta de análisis no encontrada. Ejecuta analysis_generator.py primero")

# Instancia global del cargador de datos
data_loader = DataLoader()

def convert_numpy_types(obj):
    """Convertir tipos numpy a tipos Python nativos"""
    if isinstance(obj, np.integer):
        return int(obj)
    elif isinstance(obj, np.floating):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif isinstance(obj, dict):
        return {key: convert_numpy_types(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convert_numpy_types(item) for item in obj]
    else:
        return obj

def df_to_json_safe(df: pd.DataFrame) -> List[Dict[str, Any]]:
    """Convertir DataFrame a JSON de forma segura"""
    if df.empty:
        return []
    
    # Crear copia para no modificar el original
    df_clean = df.copy()
    
    # Paso 1: Reemplazar todos los valores NaN, inf, -inf
    df_clean = df_clean.replace([np.nan, np.inf, -np.inf], None)
    
    # Paso 2: Llenar valores None con valores por defecto según el tipo
    for col in df_clean.columns:
        if df_clean[col].dtype in ['float64', 'int64']:
            # Para columnas numéricas, usar 0
            df_clean[col] = df_clean[col].fillna(0)
        else:
            # Para columnas de texto/objeto, usar string vacío
            df_clean[col] = df_clean[col].fillna("")
    
    # Paso 3: Manejar fechas de forma más segura
    for col in df_clean.columns:
        if df_clean[col].dtype == 'object':
            # Verificar si parece ser una fecha
            sample_values = df_clean[col].dropna().head(3)
            if len(sample_values) > 0:
                try:
                    # Intentar parsear una muestra
                    pd.to_datetime(sample_values.iloc[0])
                    # Si funciona, convertir toda la columna
                    df_clean[col] = pd.to_datetime(df_clean[col], errors='coerce').dt.strftime('%Y-%m-%d')
                    # Reemplazar NaT (fechas inválidas) con string vacío
                    df_clean[col] = df_clean[col].fillna("")
                except:
                    # No es fecha, continuar
                    pass
    
    # Paso 4: Convertir a diccionario
    try:
        result = df_clean.to_dict('records')
        
        # Paso 5: Limpiar cualquier valor restante problemático
        cleaned_result = []
        for record in result:
            cleaned_record = {}
            for key, value in record.items():
                # Verificar y limpiar cada valor
                if pd.isna(value) or value is None:
                    cleaned_record[key] = ""
                elif isinstance(value, (float, int)) and (np.isnan(value) if isinstance(value, float) else False):
                    cleaned_record[key] = 0
                elif isinstance(value, float) and (np.isinf(value)):
                    cleaned_record[key] = 0
                else:
                    cleaned_record[key] = value
            cleaned_result.append(cleaned_record)
        
        return convert_numpy_types(cleaned_result)
        
    except Exception as e:
        print(f"Error converting DataFrame to JSON: {e}")
        return []

# ================================
# ENDPOINTS DEL SISTEMA (7 tablas)
# ================================

@app.get("/")
async def root():
    return {
        "message": "LC Service API - Sistema de Cotizaciones",
        "version": "1.0.0",
        "endpoints": {
            "system": "/api/system/",
            "analysis": "/api/analysis/",
            "stats": "/api/stats/"
        }
    }

@app.get("/api/system/users")
async def get_users():
    """Obtener usuarios del sistema"""
    return df_to_json_safe(data_loader.system_data.get('users', pd.DataFrame()))

@app.get("/api/system/companies")
async def get_companies():
    """Obtener empresas clientes"""
    return df_to_json_safe(data_loader.system_data.get('companies', pd.DataFrame()))

@app.get("/api/system/clients")
async def get_clients():
    """Obtener clientes individuales"""
    return df_to_json_safe(data_loader.system_data.get('clients', pd.DataFrame()))

@app.get("/api/system/categories")
async def get_categories():
    """Obtener categorías de productos"""
    return df_to_json_safe(data_loader.system_data.get('categories', pd.DataFrame()))

@app.get("/api/system/products")
async def get_products():
    """Obtener productos gastronómicos"""
    return df_to_json_safe(data_loader.system_data.get('products', pd.DataFrame()))

@app.get("/api/system/quotations")
async def get_quotations():
    """Obtener cotizaciones"""
    return df_to_json_safe(data_loader.system_data.get('quotations', pd.DataFrame()))

@app.get("/api/system/product-quotations")
async def get_product_quotations():
    """Obtener productos por cotización"""
    return df_to_json_safe(data_loader.system_data.get('product_quotation', pd.DataFrame()))

# ========================================
# ENDPOINTS DE ANÁLISIS (4 + 2 tablas)
# ========================================

@app.get("/api/analysis/pre-test-tiempo")
async def get_pre_test_tiempo():
    """Obtener datos pre-test de tiempo"""
    return df_to_json_safe(data_loader.analysis_data.get('pre_test_tiempo', pd.DataFrame()))

@app.get("/api/analysis/post-test-tiempo")
async def get_post_test_tiempo():
    """Obtener datos post-test de tiempo"""
    return df_to_json_safe(data_loader.analysis_data.get('post_test_tiempo', pd.DataFrame()))

@app.get("/api/analysis/pre-test-aceptacion")
async def get_pre_test_aceptacion():
    """Obtener datos pre-test de aceptación"""
    return df_to_json_safe(data_loader.analysis_data.get('pre_test_aceptacion', pd.DataFrame()))

@app.get("/api/analysis/post-test-aceptacion")
async def get_post_test_aceptacion():
    """Obtener datos post-test de aceptación"""
    return df_to_json_safe(data_loader.analysis_data.get('post_test_aceptacion', pd.DataFrame()))

@app.get("/api/analysis/resumen-tiempo")
async def get_resumen_tiempo():
    """Obtener resumen estadístico de tiempo"""
    return df_to_json_safe(data_loader.analysis_data.get('resumen_tiempo', pd.DataFrame()))

@app.get("/api/analysis/resumen-aceptacion")
async def get_resumen_aceptacion():
    """Obtener resumen estadístico de aceptación"""
    return df_to_json_safe(data_loader.analysis_data.get('resumen_aceptacion', pd.DataFrame()))

# =====================================
# ENDPOINTS DE ESTADÍSTICAS
# =====================================

@app.get("/api/stats/dashboard")
async def get_dashboard_stats():
    """Estadísticas para el dashboard principal"""
    try:
        quotations = data_loader.system_data.get('quotations', pd.DataFrame())
        products = data_loader.system_data.get('products', pd.DataFrame())
        clients = data_loader.system_data.get('clients', pd.DataFrame())
        companies = data_loader.system_data.get('companies', pd.DataFrame())
        
        if quotations.empty:
            return {"error": "No hay datos de cotizaciones"}
        
        # Estadísticas básicas - convertir a tipos Python
        total_cotizaciones = int(len(quotations))
        total_productos = int(len(products))
        total_clientes = int(len(clients))
        total_empresas = int(len(companies))
        
        # Cotizaciones por estado
        estados = {}
        if 'estado' in quotations.columns:
            estados_series = quotations['estado'].value_counts()
            estados = {str(k): int(v) for k, v in estados_series.items()}
        
        # Ventas totales
        ventas_totales = float(quotations['total_soles'].sum()) if 'total_soles' in quotations.columns else 0.0
        
        # Tiempo promedio
        tiempo_promedio = float(quotations['tiempo_proceso_min'].mean()) if 'tiempo_proceso_min' in quotations.columns else 0.0
        
        return {
            "totales": {
                "cotizaciones": total_cotizaciones,
                "productos": total_productos,
                "clientes": total_clientes,
                "empresas": total_empresas
            },
            "estados_cotizaciones": estados,
            "ventas_totales_soles": round(ventas_totales, 2),
            "tiempo_promedio_min": round(tiempo_promedio, 2)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error calculando estadísticas: {str(e)}")

@app.get("/api/stats/analysis-comparison")
async def get_analysis_comparison():
    """Comparación pre-test vs post-test para gráficos"""
    try:
        # Datos de tiempo
        pre_tiempo = data_loader.analysis_data.get('pre_test_tiempo', pd.DataFrame())
        post_tiempo = data_loader.analysis_data.get('post_test_tiempo', pd.DataFrame())
        
        # Datos de aceptación
        pre_aceptacion = data_loader.analysis_data.get('pre_test_aceptacion', pd.DataFrame())
        post_aceptacion = data_loader.analysis_data.get('post_test_aceptacion', pd.DataFrame())
        
        # Función auxiliar para conversión segura
        def safe_convert(value, default=0):
            if pd.isna(value):
                return default
            if isinstance(value, (np.integer, np.floating)):
                return float(value) if isinstance(value, np.floating) else int(value)
            return value
        
        # Calcular estadísticas de tiempo
        tiempo_pre_stats = {
            "promedio": safe_convert(pre_tiempo['tiempo_proceso_min'].mean()) if not pre_tiempo.empty else 0,
            "min": safe_convert(pre_tiempo['tiempo_proceso_min'].min()) if not pre_tiempo.empty else 0,
            "max": safe_convert(pre_tiempo['tiempo_proceso_min'].max()) if not pre_tiempo.empty else 0,
            "std": safe_convert(pre_tiempo['tiempo_proceso_min'].std()) if not pre_tiempo.empty else 0,
            "count": int(len(pre_tiempo))
        }
        
        tiempo_post_stats = {
            "promedio": safe_convert(post_tiempo['tiempo_proceso_min'].mean()) if not post_tiempo.empty else 0,
            "min": safe_convert(post_tiempo['tiempo_proceso_min'].min()) if not post_tiempo.empty else 0,
            "max": safe_convert(post_tiempo['tiempo_proceso_min'].max()) if not post_tiempo.empty else 0,
            "std": safe_convert(post_tiempo['tiempo_proceso_min'].std()) if not post_tiempo.empty else 0,
            "count": int(len(post_tiempo))
        }
        
        # Calcular estadísticas de aceptación
        aceptacion_pre_stats = {
            "aceptadas": 0,
            "rechazadas": 0,
            "porcentaje": 0.0,
            "count": int(len(pre_aceptacion))
        }
        
        if not pre_aceptacion.empty and 'estado_aceptacion' in pre_aceptacion.columns:
            aceptadas_pre = (pre_aceptacion['estado_aceptacion'] == 'Aceptada').sum()
            rechazadas_pre = (pre_aceptacion['estado_aceptacion'] == 'Rechazada').sum()
            aceptacion_pre_stats.update({
                "aceptadas": int(aceptadas_pre),
                "rechazadas": int(rechazadas_pre),
                "porcentaje": round(float((pre_aceptacion['estado_aceptacion'] == 'Aceptada').mean() * 100), 1)
            })
        
        aceptacion_post_stats = {
            "aceptadas": 0,
            "rechazadas": 0,
            "porcentaje": 0.0,
            "count": int(len(post_aceptacion))
        }
        
        if not post_aceptacion.empty and 'estado_aceptacion' in post_aceptacion.columns:
            aceptadas_post = (post_aceptacion['estado_aceptacion'] == 'Aceptada').sum()
            rechazadas_post = (post_aceptacion['estado_aceptacion'] == 'Rechazada').sum()
            aceptacion_post_stats.update({
                "aceptadas": int(aceptadas_post),
                "rechazadas": int(rechazadas_post),
                "porcentaje": round(float((post_aceptacion['estado_aceptacion'] == 'Aceptada').mean() * 100), 1)
            })
        
        result = {
            "tiempo": {
                "pre_test": tiempo_pre_stats,
                "post_test": tiempo_post_stats
            },
            "aceptacion": {
                "pre_test": aceptacion_pre_stats,
                "post_test": aceptacion_post_stats
            }
        }
        
        # Calcular mejoras
        if tiempo_pre_stats["promedio"] > 0:
            mejora_tiempo = ((tiempo_pre_stats["promedio"] - tiempo_post_stats["promedio"]) / tiempo_pre_stats["promedio"]) * 100
            result["mejoras"] = {
                "tiempo_reduccion_porcentaje": round(mejora_tiempo, 1)
            }
        
        if aceptacion_pre_stats["porcentaje"] > 0:
            mejora_aceptacion = ((aceptacion_post_stats["porcentaje"] - aceptacion_pre_stats["porcentaje"]) / aceptacion_pre_stats["porcentaje"]) * 100
            if "mejoras" not in result:
                result["mejoras"] = {}
            result["mejoras"]["aceptacion_incremento_porcentaje"] = round(mejora_aceptacion, 1)
        
        return result
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error en análisis comparativo: {str(e)}")

@app.get("/api/stats/reload-data")
async def reload_data():
    """Recargar todos los datos (útil durante desarrollo)"""
    global data_loader
    data_loader = DataLoader()
    return {"message": "Datos recargados exitosamente"}

# =====================================
# CONFIGURACIÓN DEL SERVIDOR
# =====================================

if __name__ == "__main__":
    print("🚀 Iniciando LC Service API Server")
    print("=" * 40)
    print("📍 URL: http://localhost:3001")
    print("📖 Docs: http://localhost:3001/docs")
    print("🔧 Admin: http://localhost:3001/redoc")
    print("=" * 40)
    
    uvicorn.run(
        "python_backend:app", 
        host="127.0.0.1",
        port=3001,
        reload=True,
        log_level="info"
    )