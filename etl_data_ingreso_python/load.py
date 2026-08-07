import pandas as pd
from config import url
from sqlalchemy import create_engine, text, Integer, String




# 3 ----------------------ETL - Load---------------------------

def engine_DB(DB_name,crear_DB=False,conectar_DB=True):
    """Conecta a la base de datos existente en SQL. 
    De no existir la crea"""
    if conectar_DB:
        ## Conexion a base de datos creada
        DB_url = url + f"/{DB_name}"
        DB_engine = create_engine(DB_url,echo=False)

        return DB_engine
        
    elif crear_DB:
        ## Si no existe, crear base de datos en SQL
        engine = create_engine(url,echo=False)
        with engine.connect() as conn:
            conn.execute(text(f"CREATE DATABASE {DB_name}")) 

        print(f"Base de datos '{DB_name}' creada")
        return engine_DB(DB_name)



def tipo_variable(df):
    """ Cambia tipo de variables SQL"""
    
    variable_sql = {}
    for columna, tipo in df.dtypes.items():
        if tipo=="int64":
            variable_sql[columna] = Integer
        elif tipo=="str":
            variable_sql[columna] = String(100)

    return variable_sql
    


def cargar_tabla(DB_name,df,nombre_tabla,nombre_index):
    """ Carga la tabla a la base de datos SQL"""

    if df.empty:
        print(f"Tabla de datos {nombre_tabla} no se cargó a la {DB_name}")

    else:
        ## Tipo de variables
        variable_sql= tipo_variable(df)

        ## Conexion a la base de datos
        engine =engine_DB(DB_name)

        ## Carga de dataframe a la base de datos
        df.to_sql(name=nombre_tabla,
                    con= engine,
                    if_exists="replace",
                    index = True,
                    index_label= nombre_index,
                    chunksize=5000,        #carga por bloques
                    method="multi",        #optimizacion
                    dtype=variable_sql)

        ## Establecer id como PK
        with engine.connect() as conn:
            conn.execute(text(f"ALTER TABLE {nombre_tabla} ADD PRIMARY KEY ({nombre_index});"))

        print(f'Tabla {nombre_tabla} cargada a la BD {DB_name}')
        return





def cargar_INEI(DB_name,df):
    """ Carga de tabla ingresos_inei a la base de datos SQL"""
    cargar_tabla(DB_name,df,nombre_tabla="ingresos_inei",nombre_index="id")
    return



def cargar_ENUT_actividad(DB_name,df):
    """ Carga de tabla actividad_enut a la base de datos SQL"""
    cargar_tabla(DB_name,df,nombre_tabla="actividad_enut",nombre_index="id_registro")
    return


def cargar_ENUT_datos(DB_name,df):
    """ Carga de tabla datos_enut a la base de datos SQL"""
    cargar_tabla(DB_name,df,nombre_tabla="datos_enut",nombre_index="id_registro")
    return

