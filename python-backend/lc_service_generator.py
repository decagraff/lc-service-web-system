#!/usr/bin/env python3
"""
Generador de Tablas CSV para LC Service
Sistema de cotización de equipos gastronómicos

Empresa: LC Service - Fabricación y mantenimiento de equipos gastronómicos
Proyecto: Implementación de sistema web para gestión de cotizaciones
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from faker import Faker
import os

# Configurar faker para datos en español
fake = Faker('es_ES')
np.random.seed(42)
random.seed(42)

class LCServiceDataGenerator:
    def __init__(self):
        self.base_date = datetime(2024, 1, 1)
        self.current_date = datetime(2024, 12, 31)
        
        # Datos base para generar información coherente
        self.equipos_gastronomicos = [
            {"nombre": "Cocina Industrial 6 Hornillas", "categoria": "Cocinas", "precio_base": 2500},
            {"nombre": "Horno Convector Electrico", "categoria": "Hornos", "precio_base": 4500},
            {"nombre": "Freidora Industrial 20L", "categoria": "Freidoras", "precio_base": 1800},
            {"nombre": "Refrigeradora Comercial 4 Puertas", "categoria": "Refrigeración", "precio_base": 3200},
            {"nombre": "Campana Extractora Industrial", "categoria": "Ventilación", "precio_base": 1500},
            {"nombre": "Plancha Industrial de Acero", "categoria": "Planchas", "precio_base": 1200},
            {"nombre": "Batidora Industrial 20L", "categoria": "Equipos de Mezcla", "precio_base": 2200},
            {"nombre": "Lavadero Industrial 2 Pozas", "categoria": "Lavado", "precio_base": 800},
            {"nombre": "Mesa de Trabajo Acero Inox", "categoria": "Mobiliario", "precio_base": 650},
            {"nombre": "Congeladora Horizontal 500L", "categoria": "Refrigeración", "precio_base": 2800},
            {"nombre": "Parrilla Industrial a Gas", "categoria": "Parrillas", "precio_base": 1900},
            {"nombre": "Licuadora Industrial 15L", "categoria": "Equipos de Mezcla", "precio_base": 1100},
            {"nombre": "Cortadora de Embutidos", "categoria": "Equipos de Corte", "precio_base": 1600},
            {"nombre": "Tostadora Industrial", "categoria": "Equipos Especiales", "precio_base": 900},
            {"nombre": "Cafetera Espresso Comercial", "categoria": "Bebidas", "precio_base": 3500}
        ]
        
        self.marcas = ["NOVA", "GASTRO", "INOXPERU", "CHEF", "INDUSTRIAL PLUS", "COCINA PRO"]
        
        self.giros_negocio = [
            "Restaurante", "Hotel", "Cafetería", "Panadería", "Catering",
            "Pollería", "Cevichería", "Pizzería", "Fast Food", "Comida Buffet"
        ]
        
        self.estados_cotizacion = ["Pendiente", "Enviada", "Aceptada", "Rechazada", "Vencida"]
        
    def generate_users(self, n=5):
        """Generar tabla de usuarios del sistema"""
        users = []
        roles = ["admin", "vendedor", "supervisor"]
        
        for i in range(1, n + 1):
            user = {
                "id": i,
                "name": fake.name(),
                "email": fake.email(),
                "password": "hashed_password_" + str(i),
                "role": random.choice(roles),
                "created_at": fake.date_time_between(self.base_date, self.current_date)
            }
            users.append(user)
        
        return pd.DataFrame(users)
    
    def generate_companies(self, n=15):
        """Generar tabla de empresas clientes"""
        companies = []
        
        for i in range(1, n + 1):
            # Generar RUC peruano válido (11 dígitos)
            ruc = "20" + str(random.randint(100000000, 999999999))
            
            company = {
                "id": i,
                "razon_social": f"{fake.company()} {random.choice(['SAC', 'SRL', 'EIRL'])}",
                "ruc": ruc,
                "giro_negocio": random.choice(self.giros_negocio),
                "direccion": fake.address(),
                "telefono": fake.phone_number(),
                "email": fake.company_email(),
                "contacto_principal": fake.name(),
                "created_at": fake.date_time_between(self.base_date, self.current_date)
            }
            companies.append(company)
        
        return pd.DataFrame(companies)
    
    def generate_clients(self, companies_df, n=25):
        """Generar tabla de clientes individuales"""
        clients = []
        
        for i in range(1, n + 1):
            # Asignar company_id (algunas empresas pueden tener múltiples contactos)
            company_id = random.choice(companies_df['id'].tolist()) if random.random() > 0.3 else None
            
            client = {
                "id": i,
                "name": fake.name(),
                "dni": fake.random_int(min=10000000, max=99999999),
                "email": fake.email(),
                "telefono": fake.phone_number(),
                "direccion": fake.address(),
                "cargo": random.choice(["Gerente", "Jefe de Cocina", "Administrador", "Propietario"]),
                "company_id": company_id,
                "created_at": fake.date_time_between(self.base_date, self.current_date)
            }
            clients.append(client)
        
        return pd.DataFrame(clients)
    
    def generate_categories(self):
        """Generar tabla de categorías de productos"""
        categorias = [
            {"id": 1, "nombre": "Cocinas", "descripcion": "Cocinas industriales y comerciales"},
            {"id": 2, "nombre": "Hornos", "descripcion": "Hornos convectores y tradicionales"},
            {"id": 3, "nombre": "Freidoras", "descripcion": "Freidoras industriales y comerciales"},
            {"id": 4, "nombre": "Refrigeración", "descripcion": "Refrigeradoras y congeladoras comerciales"},
            {"id": 5, "nombre": "Ventilación", "descripcion": "Campanas extractoras y sistemas de ventilación"},
            {"id": 6, "nombre": "Planchas", "descripcion": "Planchas industriales para cocina"},
            {"id": 7, "nombre": "Equipos de Mezcla", "descripcion": "Batidoras y licuadoras industriales"},
            {"id": 8, "nombre": "Lavado", "descripcion": "Lavaderos y equipos de limpieza"},
            {"id": 9, "nombre": "Mobiliario", "descripcion": "Mesas de trabajo y mobiliario de acero"},
            {"id": 10, "nombre": "Parrillas", "descripcion": "Parrillas industriales a gas y carbón"},
            {"id": 11, "nombre": "Equipos de Corte", "descripcion": "Cortadoras y equipos de preparación"},
            {"id": 12, "nombre": "Equipos Especiales", "descripcion": "Equipos especializados de cocina"},
            {"id": 13, "nombre": "Bebidas", "descripcion": "Equipos para preparación de bebidas"}
        ]
        
        for cat in categorias:
            cat["created_at"] = fake.date_time_between(self.base_date, self.current_date)
        
        return pd.DataFrame(categorias)
    
    def generate_products(self, categories_df, n=30):
        """Generar tabla de productos"""
        products = []
        category_map = dict(zip(categories_df['nombre'], categories_df['id']))
        
        # Usar equipos base y generar variaciones
        for i, equipo in enumerate(self.equipos_gastronomicos, 1):
            if i > n:
                break
                
            # Variación de precio ±20%
            precio_base = equipo["precio_base"]
            precio_final = precio_base + random.randint(-int(precio_base*0.2), int(precio_base*0.2))
            
            product = {
                "id": i,
                "nombre": equipo["nombre"],
                "marca": random.choice(self.marcas),
                "modelo": f"LC-{random.randint(1000, 9999)}",
                "category_id": category_map.get(equipo["categoria"], 1),
                "precio_soles": precio_final,
                "stock": random.randint(5, 50),
                "descripcion": f"{equipo['nombre']} de alta calidad para uso comercial e industrial",
                "garantia_meses": random.choice([12, 18, 24, 36]),
                "created_at": fake.date_time_between(self.base_date, self.current_date)
            }
            products.append(product)
        
        # Generar productos adicionales si es necesario
        while len(products) < n:
            equipo = random.choice(self.equipos_gastronomicos)
            precio_base = equipo["precio_base"]
            precio_final = precio_base + random.randint(-int(precio_base*0.3), int(precio_base*0.3))
            
            product = {
                "id": len(products) + 1,
                "nombre": f"{equipo['nombre']} Plus",
                "marca": random.choice(self.marcas),
                "modelo": f"LC-{random.randint(1000, 9999)}",
                "category_id": category_map.get(equipo["categoria"], 1),
                "precio_soles": precio_final,
                "stock": random.randint(0, 30),
                "descripcion": f"Versión mejorada de {equipo['nombre']}",
                "garantia_meses": random.choice([12, 18, 24]),
                "created_at": fake.date_time_between(self.base_date, self.current_date)
            }
            products.append(product)
        
        return pd.DataFrame(products)
    
    def generate_quotations(self, clients_df, n=50):
        """Generar tabla de cotizaciones"""
        quotations = []
        
        for i in range(1, n + 1):
            client_id = random.choice(clients_df['id'].tolist())
            fecha_cotizacion = fake.date_time_between(self.base_date, self.current_date)
            
            # Simular tiempos de proceso (para el análisis posterior)
            # Pre-test: tiempos altos (proceso manual)
            # Post-test: tiempos bajos (con sistema web)
            es_pre_test = fecha_cotizacion < datetime(2024, 7, 1)  # Julio como punto de corte
            
            if es_pre_test:
                tiempo_proceso = random.randint(120, 480)  # 2-8 horas (proceso manual lento)
                probabilidad_aceptacion = 0.3  # Baja aceptación
            else:
                tiempo_proceso = random.randint(15, 60)   # 15-60 minutos (con sistema web)
                probabilidad_aceptacion = 0.7  # Alta aceptación
            
            aceptada = random.random() < probabilidad_aceptacion
            estado = random.choice(self.estados_cotizacion)
            
            # Si está aceptada, el estado debe ser coherente
            if aceptada:
                estado = "Aceptada"
            elif not aceptada and random.random() > 0.5:
                estado = "Rechazada"
            
            # Calcular fecha de respuesta
            dias_respuesta = random.randint(1, 7)
            fecha_respuesta = fecha_cotizacion + timedelta(days=dias_respuesta) if estado != "Pendiente" else None
            
            quotation = {
                "id": i,
                "client_id": client_id,
                "fecha_cotizacion": fecha_cotizacion,
                "estado": estado,
                "total_soles": 0,  # Se calculará después con los productos
                "tiempo_proceso_min": tiempo_proceso,
                "fecha_respuesta": fecha_respuesta,
                "aceptada": aceptada,
                "observaciones": fake.text(max_nb_chars=100) if random.random() > 0.7 else "",
                "created_at": fecha_cotizacion
            }
            quotations.append(quotation)
        
        return pd.DataFrame(quotations)
    
    def generate_product_quotation(self, quotations_df, products_df, avg_products_per_quote=3):
        """Generar tabla de productos por cotización"""
        product_quotations = []
        id_counter = 1
        
        for _, quotation in quotations_df.iterrows():
            # Número de productos por cotización (1-6)
            num_products = random.randint(1, 6)
            selected_products = random.sample(products_df['id'].tolist(), min(num_products, len(products_df)))
            
            subtotal_cotizacion = 0
            
            for product_id in selected_products:
                product = products_df[products_df['id'] == product_id].iloc[0]
                cantidad = random.randint(1, 3)
                precio_unitario = product['precio_soles']
                
                # Aplicar descuentos ocasionales
                if random.random() > 0.8:  # 20% de probabilidad de descuento
                    descuento = random.uniform(0.05, 0.15)  # 5-15% descuento
                    precio_unitario = precio_unitario * (1 - descuento)
                
                subtotal = cantidad * precio_unitario
                subtotal_cotizacion += subtotal
                
                product_quotation = {
                    "id": id_counter,
                    "quotation_id": quotation['id'],
                    "product_id": product_id,
                    "cantidad": cantidad,
                    "precio_unitario": round(precio_unitario, 2),
                    "subtotal": round(subtotal, 2),
                    "descuento_aplicado": round((product['precio_soles'] - precio_unitario) / product['precio_soles'] * 100, 1) if precio_unitario < product['precio_soles'] else 0
                }
                product_quotations.append(product_quotation)
                id_counter += 1
            
            # Actualizar total en quotations_df
            quotations_df.loc[quotations_df['id'] == quotation['id'], 'total_soles'] = round(subtotal_cotizacion, 2)
        
        return pd.DataFrame(product_quotations)
    
    def save_all_tables(self, output_dir='lc_service_data'):
        """Generar y guardar todas las tablas"""
        
        # Crear directorio de salida
        os.makedirs(output_dir, exist_ok=True)
        
        print("🏭 Generando datos para LC Service - Equipos Gastronómicos")
        print("=" * 60)
        
        # 1. Usuarios
        print("👥 Generando usuarios del sistema...")
        users_df = self.generate_users(5)
        users_df.to_csv(f"{output_dir}/users.csv", index=False)
        print(f"   ✅ {len(users_df)} usuarios generados")
        
        # 2. Empresas clientes
        print("🏢 Generando empresas clientes...")
        companies_df = self.generate_companies(15)
        companies_df.to_csv(f"{output_dir}/companies.csv", index=False)
        print(f"   ✅ {len(companies_df)} empresas generadas")
        
        # 3. Clientes individuales
        print("👤 Generando clientes individuales...")
        clients_df = self.generate_clients(companies_df, 25)
        clients_df.to_csv(f"{output_dir}/clients.csv", index=False)
        print(f"   ✅ {len(clients_df)} clientes generados")
        
        # 4. Categorías
        print("📂 Generando categorías de productos...")
        categories_df = self.generate_categories()
        categories_df.to_csv(f"{output_dir}/categories.csv", index=False)
        print(f"   ✅ {len(categories_df)} categorías generadas")
        
        # 5. Productos
        print("⚙️ Generando productos gastronómicos...")
        products_df = self.generate_products(categories_df, 30)
        products_df.to_csv(f"{output_dir}/products.csv", index=False)
        print(f"   ✅ {len(products_df)} productos generados")
        
        # 6. Cotizaciones
        print("📋 Generando cotizaciones...")
        quotations_df = self.generate_quotations(clients_df, 50)
        
        # 7. Productos por cotización
        print("🔗 Generando productos por cotización...")
        product_quotations_df = self.generate_product_quotation(quotations_df, products_df)
        
        # Guardar cotizaciones con totales actualizados
        quotations_df.to_csv(f"{output_dir}/quotations.csv", index=False)
        product_quotations_df.to_csv(f"{output_dir}/product_quotation.csv", index=False)
        
        print(f"   ✅ {len(quotations_df)} cotizaciones generadas")
        print(f"   ✅ {len(product_quotations_df)} líneas de productos generadas")
        
        print("\n" + "=" * 60)
        print("🎉 ¡Todas las tablas generadas exitosamente!")
        print(f"\n📁 Archivos guardados en: ./{output_dir}/")
        
        # Mostrar resumen
        print("\n📊 RESUMEN DE DATOS GENERADOS:")
        print(f"   • users.csv - {len(users_df)} registros")
        print(f"   • companies.csv - {len(companies_df)} registros")
        print(f"   • clients.csv - {len(clients_df)} registros")
        print(f"   • categories.csv - {len(categories_df)} registros")
        print(f"   • products.csv - {len(products_df)} registros")
        print(f"   • quotations.csv - {len(quotations_df)} registros")
        print(f"   • product_quotation.csv - {len(product_quotations_df)} registros")
        
        # Estadísticas de cotizaciones para el análisis
        print(f"\n📈 DATOS PARA ANÁLISIS:")
        pre_test = quotations_df[quotations_df['fecha_cotizacion'] < pd.to_datetime('2024-07-01')]
        post_test = quotations_df[quotations_df['fecha_cotizacion'] >= pd.to_datetime('2024-07-01')]
        
        print(f"   • Pre-test (ene-jun): {len(pre_test)} cotizaciones")
        print(f"   • Post-test (jul-dic): {len(post_test)} cotizaciones")
        print(f"   • Tiempo promedio pre-test: {pre_test['tiempo_proceso_min'].mean():.1f} min")
        print(f"   • Tiempo promedio post-test: {post_test['tiempo_proceso_min'].mean():.1f} min")
        print(f"   • Aceptación pre-test: {pre_test['aceptada'].mean()*100:.1f}%")
        print(f"   • Aceptación post-test: {post_test['aceptada'].mean()*100:.1f}%")
        
        return {
            'users': users_df,
            'companies': companies_df,
            'clients': clients_df,
            'categories': categories_df,
            'products': products_df,
            'quotations': quotations_df,
            'product_quotation': product_quotations_df
        }

def main():
    """Función principal"""
    print("🚀 Iniciando generador de datos para LC Service")
    
    # Instalar faker si no está disponible
    try:
        generator = LCServiceDataGenerator()
        tables = generator.save_all_tables()
        
        print("\n✨ ¡Listo! Ahora puedes usar estos datos para:")
        print("   1. Crear el sistema web de cotizaciones")
        print("   2. Generar las 4 tablas de análisis (pre/post test)")
        print("   3. Realizar el análisis estadístico")
        print("   4. Crear gráficos y reportes")
        
    except ImportError:
        print("❌ Error: Se requiere instalar 'faker'")
        print("   Ejecuta: pip install faker")

if __name__ == "__main__":
    main()