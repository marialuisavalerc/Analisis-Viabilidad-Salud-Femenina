USE personas;

-- Horas a la semana que dedican a actividades remuneradas (TR) y no remuneradas (NR) personas de Lima Metropolitana y Callao (mayores a 14 años)

SELECT
	sexo,
	COUNT(*) FROM datos_enut
GROUP BY sexo;

WITH datos AS (
SELECT
	CONCAT(id, hogar, num_per) AS id_nuevo,
    depart,
    prov,
    ubigeo,
    sexo,
    edad
FROM datos_enut
WHERE sexo<> " " AND edad>=14
),


actividad AS (
SELECT
	CONCAT(id, hogar, num_per) AS id_nuevo,
    depart,
    prov,
    estado_civil,
    dia,
    act,
    min
FROM actividad_enut
WHERE (estado_civil<> " " AND estado_civil<>"0") AND dia <>"OBS"
),


actividad_sexo AS (
SELECT
	d.id_nuevo,
    d.depart,
    d.prov,
    d.sexo,
    d.edad,
    a.estado_civil,
    a.dia,
    a.act,
    a.min
FROM datos d
	JOIN actividad a ON d.id_nuevo = a.id_nuevo
),

id_filt AS(
SELECT 
	id_nuevo,
    depart,
    prov,
    sexo,
    edad,
    estado_civil,
    COALESCE(SUM(CASE WHEN dia LIKE "%1" THEN min END),0) AS act_primera,
    COALESCE(SUM(CASE WHEN dia LIKE "%2" THEN min END),0) AS act_segunda,
    COALESCE(SUM(CASE WHEN dia LIKE "%3" THEN min END),0) AS act_tercera
FROM actividad_sexo
GROUP BY 1,2,3,4,5,6
HAVING act_primera >=4320
ORDER BY act_segunda
),

tabla AS (
SELECT 
	i.id_nuevo,
    a.depart,
    a.prov,
    a.sexo,
    a.edad,
    a.estado_civil,
    a.dia,
    a.act,
    a.min
FROM actividad_sexo a
	JOIN id_filt i ON a.id_nuevo = i.id_nuevo
WHERE dia LIKE "%1"
),

tabla_horas AS (
SELECT 
	*,
    ROUND( COALESCE((CASE WHEN dia="COD_LUN_VIE_1" THEN min/60 END)*5,(CASE WHEN dia<>"COD_LUN_VIE_1" THEN min/60 END)) ,4) AS hora_sem
FROM tabla
)


SELECT
	id_nuevo,
    depart,
    prov,
    sexo,
    edad,
    estado_civil,
	act,
    ROUND(SUM(hora_sem),1) AS horas,
	ROUND(COALESCE(SUM(CASE WHEN act LIKE "%TR" THEN hora_sem END),0),1) AS act_TR,
    ROUND(COALESCE(SUM(CASE WHEN act LIKE "%ejercicio%" THEN hora_sem END),0),1)  AS act_E,
    ROUND(COALESCE(SUM(CASE WHEN act LIKE "%hogar%" THEN hora_sem END),0),1) AS act_H
FROM tabla_horas
GROUP BY 1,2,3,4,5,6,7;

