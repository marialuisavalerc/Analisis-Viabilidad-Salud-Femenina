from extract import extraer_INEI, extraer_ENUT_actividad, extraer_ENUT_datos
from transform import transformar_INEI, transformar_ENUT_actividad, transformar_ENUT_datos
from load import engine_DB,cargar_INEI, cargar_ENUT_actividad, cargar_ENUT_datos


## Creacion de base de datos-SQL
DB_name = "personas"
#engine = engine_DB(DB_name,crear_DB=True) 


## Data INEI
df_inei = extraer_INEI()
df = transformar_INEI(df_inei)
cargar_INEI(DB_name,df)

## Data ENUT actividad
df_enut1 = extraer_ENUT_actividad()
df = transformar_ENUT_actividad(df_enut1)
cargar_ENUT_actividad(DB_name,df)

## Data ENUT datos
df_enut2 = extraer_ENUT_datos()
df = transformar_ENUT_datos(df_enut2)
cargar_ENUT_datos(DB_name,df)