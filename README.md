# 📊 Proyecto: Validación de Mercado y Viabilidad para Programas de Salud Femenina - Control de Sarcopenia

## 📚 Contexto

Las personas al envejecer sufren de sarcopenia, que es la perdida de masa muscular y fuerza. En las mujeres se acelera de forma más marcada a diferencia de los hombres debido a la caidad de estrogenos tras la menopausia. Algunas de las consecuencias son la detonacion de artrosis, mayor riesgo a caidas y fracturas, dolor articular, inmunidad baja, miedo a moverse por dolor y falta de equilibrio, fatiga constante. La sarcopenia acelerada causa perdida de independencia funcional afectando la calidad de vida.
Para evitar la sarcopenia acelerada se debe construir masa muscular principalmente antes de los 30 años realizando entrenamientos de fuerza, consumir suficiente proteina, vitamina D y Omega-3 y evitar el sedentarismo prolongado.
Siendo la mejora manera de prevenir la actividad fisica y concretamente los ejercicios de potenciacion muscular.

## 🎯 Objetivo del Proyecto

El objetivo principal de este análisis es evaluar la viabilidad económica y de tiempo para introducir programas de ejercicio dirigidos a mujeres en Lima Metropolitana y Callao, enfocados en prevenir la sarcopenia acelerada.
Sabiendo que una membresía de gimnasio promedio oscila entre S/ 100 y S/ 400 mensuales, utilicé los microdatos del INEI (2026) y la ENUT (2024) para validar si el público objetivo femenino cuenta con los dos recursos críticos necesarios para acceder a estos servicios: Poder adquisitivo (Dinero) y Disponibilidad horaria (Tiempo).

## 🔍 Hallazgos Clave

**1. El Diagnóstico del Deporte o Ejercicio**

- **El Dato:** Las personas que se ejercitan o realizan algun deporte le dedican en promedio 5 horas a la semana. El gráfico de dispersión y anillo confirma que el 33% de las personas que logran ejercitarse son mujeres.

- **Conclusión:** Existe un mercado potencial desatendido. El bajo porcentaje puede deberse a varios factores como la falta de interés, falta de tiempo y dinero.

**2. Barrera del Tiempo: Carga del Trabajo Doméstico**

- **Dato:** El gráfico de actividades revela que las mujeres dedican en promedio 32 horas semanales al trabajo del hogar no remunerado, en comparación con las 14 horas de los hombres.

- **Conclusión:** La falta de tiempo es la primera gran barrera. Las mujeres no tienen jornadas libres largas para trasladarse a un gimnasio tradicional. Los programas de ejercicio para este segmento pueden ser de corta duración (30-45 min) con horarios flexibles y en formatos híbridos o remotos.

**3. Barrera del Dinero: Capacidad de Pago**

- **Dato:** Al analizar la pestaña de ingresos, se observa que el ingreso promedio femenino se sitúa en S/ 2,176 mensuales.

- **Conclusión:** Destinar S/ 100 a S/ 400 mensuales representa entre el 5% y el 18% del ingreso promedio de una mujer. Esto reduce el mercado objetivo a un nivel socioeconómico medio-alto. Para el resto de la población femenina, el modelo de negocio debe migrar hacia servicios de bajo costo, subsidios corporativos o programas comunitarios municipales.

---

## 🛠️ Arquitectura y Tecnologías

- **Python (Pandas, SQLAlchemy):** Extracción, limpieza, tratamiento, estandarización de tipos de datos, carga a base de datos.
- **SQL (MySQL):** Agregaciones, union de tablas, filtros, transformacion de variables, exportación de datos .
- **Power BI:** Creación de medidas DAX, reporte interactivo.

---

## 📈 Reporte

![Página 1 - Tiempo de Actividades](reportes_powerbi/img/actividades2024.pngades.png)
![Página 2 - Jornada Laboral e Ingresos](reportes_powerbi/img/ingresos2026.png)
NOTA: Datos de actividades corresponden a la ENUT 2024 y los de ingresos a la encuesta de mercado laboral 2026.

## 💡Hallazgos

- **Brecha de tiempo en actividades:** Las mujeres dedican en promedio **32 horas semanales** al trabajo del hogar no remunerado, frente a **14 horas** en los varones.
- **Brecha Salarial:** El ingreso promedio mensual masculino (S/ 2,881) supera en **32.4%** al femenino (S/ 2,176), registrando una brecha de carga horaria de solo 6 horas semanales.

---

## 📁 Estructura del Repositorio

- `data_ingreso/`: Contiene dataset - 3 archivos csv
   - V_ENUT2024_200: Datos demográficos de "Encuesta Nacional de Uso del tiempo 2024"
   - V_ENUT2024_600: Datos de tiempo en actividades de "Encuesta Nacional de Uso del tiempo 2024"
   - Trim Mar-Abr-May26: Datos de "Encuesta permanente de empleo Nacional 2026" Resultados trimestrales - Lima Metropolitana y Callao
- `etl_data_ingreso_python/`: Contiene el código Python para la limpieza y transformación de datos.
- `obtencion_data_salida_sql/`: Contiene las consultas de análisis en MySQL.
- `data_salida/`: Contiene dataset - 2 archivos csv
   - actividades2024: Datos de tiempo en actividades en horas semanales - Lima Metropolitana y Callao, 2024
   - ingresos2026: Datos de ingresos mensuales y horas trajadas a la semana - Lima Metropolina y Callao, 2026
- `reportes_powerbi/`: Archivo `.pbix` y versión PDF del dashboard.

NOTA: data_ingreso (.gitignore)

### 📖 Documentación

Para revisar la descripción detallada de los datos de ingreso y descrioción de los datos de salida, consulta el Diccionario de Datos

<details>
<summary>🔍 <b>Haz clic aquí para desplegar el Diccionario de Datos </b></summary>

### Datos de Ingreso - Origen INEI 2026

Dataset:Trim Mar-Abr-May26.csv
Descripción: Datos de "Encuesta permanente de empleo Nacional 2026" Resultados

| Variable asignada | Variable original | Descripción                                                                    |
| :---------------- | :---------------- | :----------------------------------------------------------------------------- |
| INGTOT_PLUS       | `ingtrabw`        | Ingreso mensula, ocupacion principal y secundaria con ingresos extraordinarios |
| INGTOT_1          | `INGTOTP`         | Ingreso principal mensual                                                      |
| INGTOT            | `INGTOT`          | Ingresos totales                                                               |
| IND_2E            | `D350`            | Ingreso mensual en especies por actividad secundaria - trabajo independiente   |
| DEP_2E            | `D347_T`          | Ingreso mensual en especies por actividad secundaria - trabajo dependiente     |
| IND_2             | `I348`            | Ingreso mensual monetario por actividad secundaria - trabajo independiente     |
| DEP_2             | `I345_1`          | Ingreso mensual monetario por actividad secundaria - trabajo dependiente       |
| IND_1E            | `D344`            | Ingreso mensual en especies por actividad principal - trabajo independiente    |
| IND_1             | `I342`            | Ingreso mensual monetario por actividad principal - trabajo independiente      |
| DEP_1E            | `D341_T`          | Ingreso mensual en especies por actividad principal - trabajo dependiente      |
| DEP_1             | `I339_1`          | Ingreso mensual monetario por actividad principal - trabajo dependiente        |
| OCUPACION         | `OCUP300`         | Nivel de ocupación (1-4)                                                       |
| CON_EXP           | `C359`            | Tuvo trabajo anterior (1.Si 2. No)                                             |
| SEXO              | `C207`            | Sexo (1. Hombre 2. Mujer )                                                     |
| EDAD              | `C208`            | Edad                                                                           |
| ROL_HOGAR         | `C203`            | Relación en el hogar (1.Jefe/a 2. Esposa 4. Nuera 3.Hija 6. Madre)             |
| REGION            | `REGION`          | Región (1.Lima metropolitana 2. Resto urbano 3. Rural)                         |
| MES               | `MES`             | Mes de encuesta                                                                |
| ANIO              | `ANIO`            | Año de censo                                                                   |
| HORAS_1           | `C318_T`          | Horas trabajadas la semana pasada en ocupacion principal                       |
| HORAS_2           | `C328_T`          | Horas trabajadas la semana pasada en ocupaciones secundarias                   |
| HORAST            | `whoraT`          | Hora total de los ocupados                                                     |
| HORASTN           | `C331`            | Horas que trabaja a la semana en todas las ocupaciones                         |

Fuente: https://www.inei.gob.pe/media/difusion/apps/

### Datos de Ingreso - Origen ENUT 2024

Dataset: V_ENUT2024_600.csv
Descripción: Datos de tiempo en actividades de "Encuesta Nacional de Uso del tiempo 2024"

| Variable asignada | Variable original | Descripción                                                         |
| :---------------- | :---------------- | :------------------------------------------------------------------ |
| ID                | `ID`              | Identificador de hogar                                              |
| HOGAR             | `HOGAR`           | Número de hogar                                                     |
| NUM_PER           | `P201`            | Número de persona dentro de hogar                                   |
| COD_DEPART        | `CCDD`            | Código de departamento                                              |
| DEPART            | `NOMBREDD`        | Nombre de departamento                                              |
| COD_PROV          | `CCPP`            | Código de provincia                                                 |
| PROV              | `NOMBREPP`        | Nombre de provincia                                                 |
| UBIGEO            | `UBIGEO`          | Código de ubicación geografica                                      |
| HORA_ID           | `HORA_ID`         | Hora                                                                |
| ESTADO_CIVIL      | `ESTADO_CIVIL`    | 1 Conviviente 2 Casado 3 Viudo 4 Divorciado 5 Separado 6 soltero    |
| COD_LUN_VIE_1     | `P600_DSEM_ACT1`  | Códigos de actividad realizada principal de lunes-viernes           |
| COD_LUN_VIE_2     | `P600_DSEM_ACT2`  | Códigos de actividad realizada secundaria paralela de lunes-viernes |
| COD_LUNE_VIER_3   | `P600_DSEM_ACT3`  | Códigos de actividad realizada terciaria paralela de lunes-viernes  |
| COD_SAB_1         | `P600_SAB_ACT1`   | Códigos de actividad realizada principal en sábado                  |
| COD_SAB_2         | `P600_SAB_ACT2`   | Códigos de actividad realizada secundaria paralela en sábado        |
| COD_SAB_3         | `P600_SAB_ACT3`   | Códigos de actividad realizada terciaria paralela en sábado         |
| COD_DOM_1         | `P600_DOM_ACT1`   | Códigos de actividad realizada principal en domingo                 |
| COD_DOM_2         | `P600_DOM_ACT2`   | Códigos de actividad realizada secundaria paralela en domingo       |
| COD_DOM_3         | `P600_DOM_ACT3`   | Códigos de actividad realizada terciaria paralela en domingo        |
| OBS               | `OBS_CAP600`      | Observaciones                                                       |

Fuente:https://proyectos.inei.gob.pe/microdatos/index.htm

### Datos de Ingreso - Origen ENUT 2024

Dataset: V_ENUT2024_200.csv
Descripción: Datos demográficos de "Encuesta Nacional de Uso del tiempo 2024"

| Variable asignada | Variable original | Descripción                       |
| :---------------- | :---------------- | :-------------------------------- |
| ID                | `ID`              | Identificador de hogar            |
| HOGAR             | `HOGAR`           | Número de hogar                   |
| NUM_PER           | `P201`            | Número de persona dentro de hogar |
| COD_DEPART        | `CCDD`            | Código de departamento            |
| DEPART            | `NOMBREDD`        | Nombre de departamento            |
| COD_PROV          | `CCPP`            | Código de provincia               |
| PROV              | `NOMBREPP`        | Nombre de provincia               |
| UBIGEO            | `UBIGEO`          | Código de ubicación geografica    |
| SEXO              | `P204`            | Sexo                              |
| EDAD              | `P205_A`          | Edad                              |

Fuente:https://proyectos.inei.gob.pe/microdatos/index.htm

### Datos de Salida - Tabla Final Procesada

Dataset: actividades2024.csv
Descripción: Datos de tiempo en actividades en horas semanales - Lima Metropolitana y Callao, 2024

| Variable       | Tipo de Dato (SQL) | Descripción                                                       |
| :------------- | :----------------- | :---------------------------------------------------------------- |
| `id_nuevo`     | bigint             | Id                                                                |
| `depart`       | varchar(100)       | Departamento                                                      |
| `prov`         | varchar(100)       | Provincia                                                         |
| `sexo`         | varchar(100)       | Sexo                                                              |
| `edad`         | int                | Edad                                                              |
| `estado_civil` | varchar(100)       | Estado civil                                                      |
| `act`          | varchar(100)       | Actividad                                                         |
| `horas`        | varchar(100)       | Horas                                                             |
| `act_TR`       | int                | Tiempo en horas por actividad - trabajo remunerado                |
| `act_E`        | int                | Tiempo en horas por actividad - ejercicio o deporte no remunerado |
| `act_H`        | int                | Tiempo en horas por actividad - trabajo en el hogar no remunerado |

### Datos de Salida - Tabla Final Procesada

Dataset: ingreso2026.csv
Descripción: Datos de ingresos mensuales y horas trajadas a la semana - Lima Metropolina y Callao, 2026

| Variable      | Tipo de Dato (SQL) | Descripción                                                     |
| :------------ | :----------------- | :-------------------------------------------------------------- |
| `id`          | bigint             | Id                                                              |
| `anio`        | int                | Año de encuesta                                                 |
| `mes`         | varchar(100)       | Mes de encuesta                                                 |
| `rol_hogar`   | varchar(100)       | Rol en el hogar                                                 |
| `sexo`        | varchar(100)       | Sexo                                                            |
| `edad`        | int                | Edad                                                            |
| `con_exp`     | varchar(100)       | Responde a la pregunta ¿ha trabajado anteriormente?             |
| `ocupación`   | varchar(100)       | Tipo de población en edad de trabajar(desde 14 años)            |
| `i_dep1`      | int                | Ingreso mensual en soles por actividad principal dependiente    |
| `i_ind1`      | int                | Ingreso mensual en soles por actividad principal independiente  |
| `i_dep2`      | int                | Ingreso mensual en soles por actividad secundaria dependiente   |
| `i_ind2`      | int                | Ingreso mensual en soles por actividad secundaria independiente |
| `i_plus`      | int                | Ingreso adicional en soles por actividad                        |
| `horas_1`     | int                | Horas semanales por actividad principal                         |
| `horas_2`     | int                | Horas semanales por actividad secundaria                        |
| `i_total`     | int                | Ingreso mensual en soles                                        |
| `horas_total` | int                | Horas semanales totales                                         |

</details>

---

## 👤 Autor

Desarrollado por **Maria Luisa Valer**  
Si tienes alguna sugerencia o consulta sobre el proyecto, puedes escribirme a mi correo electrónico.<br>
mailto:mariavalerc@gmail.com <br>
Fecha de creación: 06/08/2026 <br>
[![Email](https://img.shields.io/badge/Email-D14836?style=for-the-badge&logo=gmail&logoColor=white)](mailto:mariavalerc@gmail.com)

