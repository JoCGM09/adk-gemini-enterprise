El sistema está configurado para razonar y responder preguntas como:

1. "¿Cuantos empleados activos hay en el Departamento de Finanzas y cual es su
gasto total en salarios?"
Razonamiento: El agente busca el ID del departamento de Finanzas (20) y
luego filtra /hr/employees por ese ID y por estatus "ACTIVO" para realizar el
conteo y la suma.
2. "Muéstrame un listado de empleados de nivel 'Director' en la región
Metropolitana."
Razonamiento: Llama a /hr/employees con filtros de level=Director y
region=Metropolitana.
3. "¿Cual es el gasto mensual en salarios desglosado por departamento?"
Razonamiento: Obtiene todos los empleados de /hr/employees, agrupa por
department_id y presenta un resumen ejecutivo con tablas comparativas.

*