CREATE TABLE IF NOT EXISTS hr_departments (
    department_id INTEGER PRIMARY KEY,
    department_name VARCHAR(100),
    parent_department_id INTEGER,
    region VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS hr_employees (
    emp_id INTEGER PRIMARY KEY,
    full_name VARCHAR(100),
    department_id INTEGER REFERENCES hr_departments(department_id),
    job_title VARCHAR(100),
    salary DECIMAL(10,2),
    status VARCHAR(20),
    region VARCHAR(50),
    level_name VARCHAR(50)
);

INSERT INTO hr_departments (department_id, department_name, parent_department_id, region) VALUES 
(10, 'Dirección General de Hacienda', NULL, 'Metropolitana'),
(20, 'Departamento de Finanzas', 10, 'Metropolitana'),
(30, 'Dirección de Salud Pública', NULL, 'Metropolitana')
ON CONFLICT (department_id) DO NOTHING;

INSERT INTO hr_employees (emp_id, full_name, department_id, job_title, salary, status, region, level_name) VALUES 
(101, 'Juan Pérez (Cloud SQL)', 10, 'Director General', 5500, 'ACTIVO', 'Metropolitana', 'Director'),
(102, 'María García (Cloud SQL)', 10, 'Analista Senior', 3200, 'ACTIVO', 'Metropolitana', 'Analista'),
(103, 'Carlos Rodríguez (Cloud SQL)', 20, 'Jefe de Departamento', 4100, 'ACTIVO', 'Metropolitana', 'Jefe')
ON CONFLICT (emp_id) DO NOTHING;
