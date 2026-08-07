import pandas as pd
from config import ruta_datasetINEI_csv,ruta_datasetENUT1_csv, ruta_datasetENUT2_csv


# 1 ---------------------ETL - Extract ------------------

def leer_archivo(ruta):
    """Lee archivo csv"""
    try:
        df=pd.read_csv(ruta,sep=",",encoding="latin-1",low_memory=False)
        print('Extracción de datos completada')

    except FileNotFoundError:
        df=pd.DataFrame()
        print('Extracción de datos incompleta: No se encontraron datos')
    return df


## Extaer dataset
def extraer_INEI():
    """ Extracción de datos INEI"""
    df = leer_archivo(ruta_datasetINEI_csv)
    return df


def extraer_ENUT_actividad():
    """ Extraccion de datos ENUT -actividades"""
    df = leer_archivo(ruta_datasetENUT1_csv)
    return df


def extraer_ENUT_datos():
    """ Extracción de datos ENUT -datos"""
    df = leer_archivo(ruta_datasetENUT2_csv)
    return df






