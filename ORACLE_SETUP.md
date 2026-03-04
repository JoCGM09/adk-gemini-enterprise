# Configuración de Oracle 21c XE para el Asistente de RRHH

Esta guía explica cómo preparar tu base de datos Oracle 21c Express Edition para funcionar con el asistente mediante una arquitectura segura de API intermedia.

## 1. Estructura de Tablas (DDL)

Ejecuta el siguiente script en tu instancia de Oracle (SQL Developer o SQLPlus) para crear el esquema de Recursos Humanos:

```sql
-- Crear tabla de departamentos
CREATE TABLE HR_DEPARTMENTS (
    department_id NUMBER PRIMARY KEY,
    department_name VARCHAR2(100),
    parent_department_id NUMBER,
    region VARCHAR2(50)
);

-- Crear tabla de empleados
CREATE TABLE HR_EMPLOYEES (
    emp_id NUMBER PRIMARY KEY,
    full_name VARCHAR2(100),
    department_id NUMBER REFERENCES HR_DEPARTMENTS(department_id),
    job_title VARCHAR2(100),
    salary NUMBER(10,2),
    status VARCHAR2(20),
    region VARCHAR2(50),
    level_name VARCHAR2(50)
);

-- Datos de prueba iniciales
INSERT INTO HR_DEPARTMENTS VALUES (10, 'Dirección General de Hacienda', NULL, 'Metropolitana');
INSERT INTO HR_DEPARTMENTS VALUES (20, 'Departamento de Finanzas', 10, 'Metropolitana');
INSERT INTO HR_DEPARTMENTS VALUES (30, 'Dirección de Salud Pública', NULL, 'Metropolitana');

INSERT INTO HR_EMPLOYEES VALUES (101, 'Juan Pérez', 10, 'Director General', 5500, 'ACTIVO', 'Metropolitana', 'Director');
INSERT INTO HR_EMPLOYEES VALUES (102, 'María García', 10, 'Analista Senior', 3200, 'ACTIVO', 'Metropolitana', 'Analista');
INSERT INTO HR_EMPLOYEES VALUES (103, 'Carlos Rodríguez', 20, 'Jefe de Departamento', 4100, 'ACTIVO', 'Metropolitana', 'Jefe');
COMMIT;
```

## 2. Implementación de la API Intermedia (ORDS)

En lugar de que el agente ejecute SQL, el asistente está diseñado para consumir endpoints REST. Si usas **Oracle REST Data Services (ORDS)**, puedes habilitar los endpoints de la siguiente manera:

```sql
-- Habilitar el esquema para REST
BEGIN
  ORDS.enable_schema(
    p_enabled             => TRUE,
    p_schema              => 'HR_USER',
    p_url_mapping_type    => 'BASE_PATH',
    p_url_mapping_pattern => 'hr',
    p_auto_rest_auth      => FALSE
  );
  
  -- Habilitar la tabla de empleados como servicio REST
  ORDS.enable_object(
    p_enabled      => TRUE,
    p_schema       => 'HR_USER',
    p_object       => 'HR_EMPLOYEES',
    p_object_type  => 'TABLE',
    p_object_alias => 'employees'
  );

  -- Habilitar la tabla de departamentos como servicio REST
  ORDS.enable_object(
    p_enabled      => TRUE,
    p_schema       => 'HR_USER',
    p_object       => 'HR_DEPARTMENTS',
    p_object_type  => 'TABLE',
    p_object_alias => 'departments'
  );
  COMMIT;
END;
/
```

## 3. Funcionamiento del Flujo de Datos

1. **Frontend**: El usuario hace una pregunta (ej: "¿Cuántos empleados hay en Finanzas?").
2. **OracleAPIAgent**: El agente razona que necesita datos de empleados y llama a la herramienta interna `fetch_oracle_data` solicitando el endpoint `/hr/employees`.
3. **Bridge Tool (`oracle_api_tools.py`)**:
   - **Modo REAL DB**: Realiza una petición `GET` a tu servidor ORDS o API intermedia.
   - **Seguridad**: El agente **nunca ve ni escribe SQL**. Solo recibe un JSON estructurado con los resultados.
4. **Respuesta**: El agente analiza el JSON recibido y genera la respuesta de negocio.

## 4. Switch de Datos (MOCK vs REAL)

En el panel de control de la aplicación (Header), puedes alternar entre:
- **MOCK**: Usa la base de datos local en memoria (rápido, para demos).
- **REAL DB**: Intenta conectar con tu Oracle 21c XE local. Para que esto funcione, asegúrate de que los parámetros en tu archivo `.env` coincidan con tu base de datos real.
