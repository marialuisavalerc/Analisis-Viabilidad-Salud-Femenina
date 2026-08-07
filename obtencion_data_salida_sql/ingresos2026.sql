USE personas;

-- Ingreso de personas segun ocupacion,sexo y horas de Lima Metropolitana y Callao (mayores a 14 años)

WITH ingresos1 AS (
SELECT
	id,
    anio,
    mes,
    rol_hogar,
    sexo,
    edad,
    con_exp,
    ocupacion,
    dep_1 + dep_1e AS i_dep1,
    ind_1 + ind_1e AS i_ind1,
    dep_2 + dep_2e AS i_dep2,
    ind_2 + ind_2e AS i_ind2,
    ingtot_plus - (dep_1 + dep_1e + ind_1 + ind_1e + dep_2 + dep_2e + ind_2 + ind_2e) AS i_plus,
    horas_1,
    horas_2
FROM ingresos_inei
)


SELECT 
	*,
    (i_dep1 + i_ind1 + i_dep2 + i_ind2 + i_plus) AS i_total,
    (horas_1 + horas_2) AS horas_total
FROM ingresos1
WHERE (ocupacion<>" " AND ocupacion<>"0" );

