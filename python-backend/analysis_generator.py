#!/usr/bin/env python3
"""
Generador de Tablas de Análisis para LC Service
Crea las 4 tablas de análisis (pre/post test) basadas en los datos del sistema

Entrada: CSVs del sistema (quotations.csv, clients.csv, etc.)
Salida: 4 tablas para análisis estadístico
"""

import pandas as pd
import numpy as np
from datetime import datetime
import os

class AnalysisGenerator:
    def __init__(self, data_dir='lc_service_data'):
        self.data_dir = data_dir
        self.analysis_dir = 'analysis_data'
        self.cutoff_date = '2024-07-01'  # Fecha de corte: antes = pre-test, después = post-test
        
    def load_system_data(self):
        """Cargar los CSVs del sistema"""
        try:
            self.quotations = pd.read_csv(f"{self.data_dir}/quotations.csv")
            self.clients = pd.read_csv(f"{self.data_dir}/clients.csv")
            self.companies = pd.read_csv(f"{self.data_dir}/companies.csv")
            self.products = pd.read_csv(f"{self.data_dir}/products.csv")
            self.product_quotations = pd.read_csv(f"{self.data_dir}/product_quotation.csv")
            
            print("✅ Datos del sistema cargados correctamente")
            return True
        except FileNotFoundError as e:
            print(f"❌ Error: No se encontró el archivo {e.filename}")
            print("   Asegúrate de tener la carpeta 'lc_service_data' con todos los CSVs")
            return False
    
    def prepare_quotations_data(self):
        """Preparar datos de cotizaciones con información adicional"""
        # Convertir fechas
        self.quotations['fecha_cotizacion'] = pd.to_datetime(self.quotations['fecha_cotizacion'])
        
        # Unir con información de clientes
        quotations_full = self.quotations.merge(
            self.clients[['id', 'name', 'company_id']], 
            left_on='client_id', 
            right_on='id', 
            suffixes=('', '_client')
        )
        
        # Unir con información de empresas (donde aplique)
        quotations_full = quotations_full.merge(
            self.companies[['id', 'razon_social', 'giro_negocio']], 
            left_on='company_id', 
            right_on='id', 
            how='left',
            suffixes=('', '_company')
        )
        
        return quotations_full
    
    def generate_tiempo_tables(self, quotations_full, n_per_group=20):
        """Generar tablas de tiempo de cotización"""
        
        # Filtrar por periodo
        pre_test = quotations_full[quotations_full['fecha_cotizacion'] < self.cutoff_date].copy()
        post_test = quotations_full[quotations_full['fecha_cotizacion'] >= self.cutoff_date].copy()
        
        # Tomar muestra de 20 registros cada uno
        if len(pre_test) >= n_per_group:
            pre_test_sample = pre_test.sample(n=n_per_group, random_state=42).reset_index(drop=True)
        else:
            pre_test_sample = pre_test.reset_index(drop=True)
        
        if len(post_test) >= n_per_group:
            post_test_sample = post_test.sample(n=n_per_group, random_state=42).reset_index(drop=True)
        else:
            post_test_sample = post_test.reset_index(drop=True)
        
        # Crear tabla Pre-test Tiempo
        pre_tiempo = pd.DataFrame({
            'id': range(1, len(pre_test_sample) + 1),
            'cotizacion_id': pre_test_sample['id'],
            'cliente': pre_test_sample['name'],
            'empresa': pre_test_sample['razon_social'].fillna('Cliente Individual'),
            'tiempo_proceso_min': pre_test_sample['tiempo_proceso_min'],
            'fecha_cotizacion': pre_test_sample['fecha_cotizacion'].dt.strftime('%Y-%m-%d'),
            'total_cotizacion': pre_test_sample['total_soles']
        })
        
        # Crear tabla Post-test Tiempo
        post_tiempo = pd.DataFrame({
            'id': range(1, len(post_test_sample) + 1),
            'cotizacion_id': post_test_sample['id'],
            'cliente': post_test_sample['name'],
            'empresa': post_test_sample['razon_social'].fillna('Cliente Individual'),
            'tiempo_proceso_min': post_test_sample['tiempo_proceso_min'],
            'fecha_cotizacion': post_test_sample['fecha_cotizacion'].dt.strftime('%Y-%m-%d'),
            'total_cotizacion': post_test_sample['total_soles']
        })
        
        return pre_tiempo, post_tiempo
    
    def generate_aceptacion_tables(self, quotations_full, n_per_group=20):
        """Generar tablas de aceptación de cotizaciones"""
        
        # Filtrar por periodo
        pre_test = quotations_full[quotations_full['fecha_cotizacion'] < self.cutoff_date].copy()
        post_test = quotations_full[quotations_full['fecha_cotizacion'] >= self.cutoff_date].copy()
        
        # Tomar muestra de 20 registros cada uno
        if len(pre_test) >= n_per_group:
            pre_test_sample = pre_test.sample(n=n_per_group, random_state=43).reset_index(drop=True)
        else:
            pre_test_sample = pre_test.reset_index(drop=True)
        
        if len(post_test) >= n_per_group:
            post_test_sample = post_test.sample(n=n_per_group, random_state=43).reset_index(drop=True)
        else:
            post_test_sample = post_test.reset_index(drop=True)
        
        # Convertir aceptación booleana a porcentaje/estado
        def calcular_aceptacion(row):
            if row['aceptada']:
                return 'Aceptada', 100
            else:
                return 'Rechazada', 0
        
        # Crear tabla Pre-test Aceptación
        pre_aceptacion_data = []
        for idx, row in pre_test_sample.iterrows():
            estado, porcentaje = calcular_aceptacion(row)
            pre_aceptacion_data.append({
                'id': idx + 1,
                'cotizacion_id': row['id'],
                'cliente': row['name'],
                'empresa': row['razon_social'] if pd.notna(row['razon_social']) else 'Cliente Individual',
                'estado_aceptacion': estado,
                'aceptacion_porcentaje': porcentaje,
                'fecha_cotizacion': row['fecha_cotizacion'].strftime('%Y-%m-%d'),
                'total_cotizacion': row['total_soles'],
                'tiempo_respuesta_dias': (pd.to_datetime(row['fecha_respuesta']) - row['fecha_cotizacion']).days if pd.notna(row['fecha_respuesta']) else None
            })
        
        pre_aceptacion = pd.DataFrame(pre_aceptacion_data)
        
        # Crear tabla Post-test Aceptación
        post_aceptacion_data = []
        for idx, row in post_test_sample.iterrows():
            estado, porcentaje = calcular_aceptacion(row)
            post_aceptacion_data.append({
                'id': idx + 1,
                'cotizacion_id': row['id'],
                'cliente': row['name'],
                'empresa': row['razon_social'] if pd.notna(row['razon_social']) else 'Cliente Individual',
                'estado_aceptacion': estado,
                'aceptacion_porcentaje': porcentaje,
                'fecha_cotizacion': row['fecha_cotizacion'].strftime('%Y-%m-%d'),
                'total_cotizacion': row['total_soles'],
                'tiempo_respuesta_dias': (pd.to_datetime(row['fecha_respuesta']) - row['fecha_cotizacion']).days if pd.notna(row['fecha_respuesta']) else None
            })
        
        post_aceptacion = pd.DataFrame(post_aceptacion_data)
        
        return pre_aceptacion, post_aceptacion
    
    def create_summary_tables(self, pre_tiempo, post_tiempo, pre_aceptacion, post_aceptacion):
        """Crear tablas resumen para análisis rápido"""
        
        # Resumen de tiempo
        tiempo_summary = pd.DataFrame({
            'Periodo': ['PRE-TEST', 'POST-TEST'],
            'N_Cotizaciones': [len(pre_tiempo), len(post_tiempo)],
            'Tiempo_Promedio_Min': [
                pre_tiempo['tiempo_proceso_min'].mean(),
                post_tiempo['tiempo_proceso_min'].mean()
            ],
            'Tiempo_Min_Min': [
                pre_tiempo['tiempo_proceso_min'].min(),
                post_tiempo['tiempo_proceso_min'].min()
            ],
            'Tiempo_Max_Min': [
                pre_tiempo['tiempo_proceso_min'].max(),
                post_tiempo['tiempo_proceso_min'].max()
            ],
            'Desviacion_Std': [
                pre_tiempo['tiempo_proceso_min'].std(),
                post_tiempo['tiempo_proceso_min'].std()
            ]
        })
        
        # Resumen de aceptación
        aceptacion_summary = pd.DataFrame({
            'Periodo': ['PRE-TEST', 'POST-TEST'],
            'N_Cotizaciones': [len(pre_aceptacion), len(post_aceptacion)],
            'Aceptadas': [
                (pre_aceptacion['estado_aceptacion'] == 'Aceptada').sum(),
                (post_aceptacion['estado_aceptacion'] == 'Aceptada').sum()
            ],
            'Rechazadas': [
                (pre_aceptacion['estado_aceptacion'] == 'Rechazada').sum(),
                (post_aceptacion['estado_aceptacion'] == 'Rechazada').sum()
            ],
            'Porcentaje_Aceptacion': [
                (pre_aceptacion['estado_aceptacion'] == 'Aceptada').mean() * 100,
                (post_aceptacion['estado_aceptacion'] == 'Aceptada').mean() * 100
            ]
        })
        
        return tiempo_summary, aceptacion_summary
    
    def save_analysis_tables(self):
        """Generar y guardar todas las tablas de análisis"""
        
        # Crear directorio de análisis
        os.makedirs(self.analysis_dir, exist_ok=True)
        
        print("📊 Iniciando generación de tablas de análisis...")
        print("=" * 50)
        
        # Cargar datos del sistema
        if not self.load_system_data():
            return False
        
        # Preparar datos
        print("🔄 Preparando datos de cotizaciones...")
        quotations_full = self.prepare_quotations_data()
        
        print(f"   • Total cotizaciones: {len(quotations_full)}")
        pre_count = len(quotations_full[quotations_full['fecha_cotizacion'] < self.cutoff_date])
        post_count = len(quotations_full[quotations_full['fecha_cotizacion'] >= self.cutoff_date])
        print(f"   • Pre-test (antes {self.cutoff_date}): {pre_count}")
        print(f"   • Post-test (después {self.cutoff_date}): {post_count}")
        
        # Generar tablas de tiempo
        print("\n⏱️ Generando tablas de tiempo...")
        pre_tiempo, post_tiempo = self.generate_tiempo_tables(quotations_full)
        
        # Guardar tablas de tiempo
        pre_tiempo.to_csv(f"{self.analysis_dir}/pre_test_tiempo.csv", index=False)
        post_tiempo.to_csv(f"{self.analysis_dir}/post_test_tiempo.csv", index=False)
        
        print(f"   ✅ pre_test_tiempo.csv - {len(pre_tiempo)} registros")
        print(f"   ✅ post_test_tiempo.csv - {len(post_tiempo)} registros")
        
        # Generar tablas de aceptación
        print("\n✅ Generando tablas de aceptación...")
        pre_aceptacion, post_aceptacion = self.generate_aceptacion_tables(quotations_full)
        
        # Guardar tablas de aceptación
        pre_aceptacion.to_csv(f"{self.analysis_dir}/pre_test_aceptacion.csv", index=False)
        post_aceptacion.to_csv(f"{self.analysis_dir}/post_test_aceptacion.csv", index=False)
        
        print(f"   ✅ pre_test_aceptacion.csv - {len(pre_aceptacion)} registros")
        print(f"   ✅ post_test_aceptacion.csv - {len(post_aceptacion)} registros")
        
        # Crear tablas resumen
        print("\n📈 Generando tablas resumen...")
        tiempo_summary, aceptacion_summary = self.create_summary_tables(
            pre_tiempo, post_tiempo, pre_aceptacion, post_aceptacion
        )
        
        # Guardar resúmenes
        tiempo_summary.to_csv(f"{self.analysis_dir}/resumen_tiempo.csv", index=False)
        aceptacion_summary.to_csv(f"{self.analysis_dir}/resumen_aceptacion.csv", index=False)
        
        print(f"   ✅ resumen_tiempo.csv")
        print(f"   ✅ resumen_aceptacion.csv")
        
        # Mostrar estadísticas finales
        print("\n" + "=" * 50)
        print("🎉 ¡Tablas de análisis generadas exitosamente!")
        print(f"\n📁 Archivos guardados en: ./{self.analysis_dir}/")
        
        print("\n📊 RESUMEN ESTADÍSTICO:")
        print("\n⏱️ TIEMPO DE PROCESO:")
        print(f"   • Pre-test: {pre_tiempo['tiempo_proceso_min'].mean():.1f} min promedio")
        print(f"   • Post-test: {post_tiempo['tiempo_proceso_min'].mean():.1f} min promedio")
        mejora_tiempo = ((pre_tiempo['tiempo_proceso_min'].mean() - post_tiempo['tiempo_proceso_min'].mean()) / pre_tiempo['tiempo_proceso_min'].mean()) * 100
        print(f"   • Mejora: {mejora_tiempo:.1f}% reducción en tiempo")
        
        print("\n✅ ACEPTACIÓN DE COTIZACIONES:")
        pre_accept_rate = (pre_aceptacion['estado_aceptacion'] == 'Aceptada').mean() * 100
        post_accept_rate = (post_aceptacion['estado_aceptacion'] == 'Aceptada').mean() * 100
        print(f"   • Pre-test: {pre_accept_rate:.1f}% aceptación")
        print(f"   • Post-test: {post_accept_rate:.1f}% aceptación")
        mejora_aceptacion = ((post_accept_rate - pre_accept_rate) / pre_accept_rate) * 100
        print(f"   • Mejora: {mejora_aceptacion:.1f}% incremento en aceptación")
        
        print("\n🚀 SIGUIENTE PASO:")
        print("   Usar estas 4 tablas para el análisis estadístico final")
        
        return True

def main():
    """Función principal"""
    print("📊 Generador de Tablas de Análisis - LC Service")
    print("Creando las 4 tablas para análisis estadístico...")
    print()
    
    # Verificar que existen los datos del sistema
    if not os.path.exists('lc_service_data'):
        print("❌ Error: No se encuentra la carpeta 'lc_service_data'")
        print("   Primero ejecuta 'lc_service_generator.py' para crear los datos del sistema")
        return
    
    # Generar análisis
    generator = AnalysisGenerator()
    success = generator.save_analysis_tables()
    
    if success:
        print("\n✨ ¡Listo para continuar con el análisis estadístico!")
    else:
        print("\n❌ Error en la generación de tablas de análisis")

if __name__ == "__main__":
    main()