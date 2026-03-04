# Configuración de Cloud SQL (PostgreSQL) para el Asistente de RRHH

Esta guía explica cómo preparar tu base de datos Cloud SQL PostgreSQL para funcionar con el asistente mediante la Bridge API.

## 1. Estructura de Tablas (PostgreSQL)

Ejecuta el siguiente script en tu instancia de Cloud SQL:

```sql
-- Crear tabla de departamentos
CREATE TABLE hr_departments (
    department_id SERIAL PRIMARY KEY,
    department_name VARCHAR(100),
    parent_department_id INTEGER,
    region VARCHAR(50)
);

-- Crear tabla de empleados
CREATE TABLE hr_employees (
    emp_id SERIAL PRIMARY KEY,
    full_name VARCHAR(100),
    department_id INTEGER REFERENCES hr_departments(department_id),
    job_title VARCHAR(100),
    salary DECIMAL(10,2),
    status VARCHAR(20),
    region VARCHAR(50),
    level_name VARCHAR(50)
);

-- Datos de prueba iniciales
INSERT INTO hr_departments (department_id, department_name, parent_department_id, region) VALUES 
(10, 'Dirección General de Hacienda', NULL, 'Metropolitana'),
(20, 'Departamento de Finanzas', 10, 'Metropolitana'),
(30, 'Dirección de Salud Pública', NULL, 'Metropolitana');

INSERT INTO hr_employees (emp_id, full_name, department_id, job_title, salary, status, region, level_name) VALUES 
(101, 'Juan Pérez', 10, 'Director General', 5500, 'ACTIVO', 'Metropolitana', 'Director'),
(102, 'María García', 10, 'Analista Senior', 3200, 'ACTIVO', 'Metropolitana', 'Analista'),
(103, 'Carlos Rodríguez', 20, 'Jefe de Departamento', 4100, 'ACTIVO', 'Metropolitana', 'Jefe');
```

## 2. Arquitectura en GCP

1. **Cloud SQL**: Base de datos central PostgreSQL.
2. **Bridge API (Cloud Run)**: Servicio intermedio que expone los datos vía REST. Desacopla el SQL del agente de IA.
3. **Hacienda Assistant (Cloud Run)**: Aplicación principal con los agentes de Google ADK.

## 3. Despliegue

El despliegue se realiza automáticamente mediante `gcloud` y Cloud Build.
- Se crean imágenes de Docker en Artifact Registry.
- Se despliegan servicios en Cloud Run con conectividad segura a Cloud SQL mediante el Proxy de Auth.
