-- Limpiar tablas para re-poblar
TRUNCATE TABLE hr_employees CASCADE;
TRUNCATE TABLE hr_departments CASCADE;

-- Poblar Departamentos
INSERT INTO hr_departments (department_id, department_name, parent_department_id, region) VALUES 
(10, 'Direccion General de Hacienda', NULL, 'Metropolitana'),
(20, 'Departamento de Finanzas', 10, 'Metropolitana'),
(30, 'Direccion de Salud Publica', NULL, 'Metropolitana'),
(40, 'Oficina de Recursos Humanos', 10, 'Norte'),
(50, 'Departamento de Auditoria', 10, 'Sur');

-- Poblar Empleados con diversidad de salarios y cargos
INSERT INTO hr_employees (emp_id, full_name, department_id, job_title, salary, status, region, level_name) VALUES 
-- Dirección General
(101, 'Juan Perez', 10, 'Director General', 7500, 'ACTIVO', 'Metropolitana', 'Director'),
(102, 'Maria Garcia', 10, 'Analista Senior', 4200, 'ACTIVO', 'Metropolitana', 'Analista'),
(103, 'Roberto Gomez', 10, 'Asesor Tecnico', 4800, 'ACTIVO', 'Metropolitana', 'Jefe'),

-- Finanzas
(201, 'Carlos Rodriguez', 20, 'Jefe de Finanzas', 5200, 'ACTIVO', 'Metropolitana', 'Jefe'),
(202, 'Ana Martinez', 20, 'Contador Publico', 3500, 'ACTIVO', 'Metropolitana', 'Analista'),
(203, 'Lucia Mendez', 20, 'Analista de Presupuesto', 3100, 'INACTIVO', 'Sur', 'Analista'),
(204, 'Ricardo Soto', 20, 'Analista de Tesoreria', 3300, 'ACTIVO', 'Metropolitana', 'Analista'),

-- Salud Pública
(301, 'Elena Vasquez', 30, 'Directora de Salud', 6800, 'ACTIVO', 'Metropolitana', 'Director'),
(302, 'Miguel Angel', 30, 'Especialista Sanitario', 4000, 'ACTIVO', 'Norte', 'Analista'),
(303, 'Sofia Loren', 30, 'Analista de Datos Salud', 3800, 'ACTIVO', 'Metropolitana', 'Analista'),
(304, 'Jorge Luis', 30, 'Inspector de Salud', 2900, 'ACTIVO', 'Metropolitana', 'Analista'),

-- RRHH
(401, 'Laura Torres', 40, 'Jefa de Personal', 4900, 'ACTIVO', 'Norte', 'Jefe'),
(402, 'Pablo Neruda', 40, 'Analista de Nominas', 3400, 'ACTIVO', 'Norte', 'Analista'),

-- Auditoria
(501, 'Gabriela Mistral', 50, 'Auditor Jefe', 5100, 'ACTIVO', 'Sur', 'Jefe'),
(502, 'Cesar Vallejo', 50, 'Analista de Riesgos', 3600, 'ACTIVO', 'Sur', 'Analista');

-- Asegurar permisos
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO hacienda_user;
