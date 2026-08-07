# Rutas de acceso a los datos
ruta_datasetINEI_csv = '../data_ingreso/Trim Mar-Abr-May26.csv'
ruta_datasetENUT1_csv = '../data_ingreso/V_ENUT2024_600.csv'
ruta_datasetENUT2_csv = '../data_ingreso/V_ENUT2024_200.csv'



# Columnas seleccionadas del datasetINEI y su renombre
columnas_INEI = {
    'ANIO':'ANIO',
    'MES':'MES',
    'C203':'ROL_HOGAR',
    'C207':'SEXO',
    'C208':'EDAD',
    'C359':'CON_EXP',
    'OCUP300':'OCUPACION',
    'I339_1':'DEP_1',
    'D341_T':'DEP_1E',
    'I342':'IND_1',
    'D344':'IND_1E',
    'I345_1':'DEP_2',
    'I348':'IND_2',
    'D347_T':'DEP_2E',
    'D350':'IND_2E',
    'INGTOT':'INGTOT',
    'INGTOTP':'INGTOT_1',
    'ingtrabw':'INGTOT_PLUS',
    'C318_T':'HORAS_1',
    'C328_T':'HORAS_2',
    'whoraT':'HORAST',
    'C331':'HORASTN'
}


columnas_ENUT_act = {
    'ID':'ID',
    'HOGAR':'HOGAR',
    'P201':'NUM_PER',
    'NOMBREDD': 'DEPART',
    'NOMBREPP': 'PROV',
    'HORA_ID': 'HORA_ID',
    'ESTADO_CIVIL':'ESTADO_CIVIL',
    'P600_DSEM_ACT1':'COD_LUN_VIE_1',
    'P600_DSEM_ACT2':'COD_LUN_VIE_2',
    'P600_DSEM_ACT3':'COD_LUN_VIE_3',
    'P600_SAB_ACT1':'COD_SAB_1',
    'P600_SAB_ACT2':'COD_SAB_2',
    'P600_SAB_ACT3':'COD_SAB_3',
    'P600_DOM_ACT1':'COD_DOM_1',
    'P600_DOM_ACT2':'COD_DOM_2',
    'P600_DOM_ACT3':'COD_DOM_3',
    'OBS_CAP600':'OBS',
}


columnas_ENUT_dat = {
    'ID':'ID',
    'HOGAR':'HOGAR',
    'P201':'NUM_PER',
    'NOMBREDD': 'DEPART',
    'NOMBREPP': 'PROV',
    'UBIGEO':'UBIGEO',
    'P204':'SEXO',
    'P205_A':'EDAD'
}




# Columnas seleccionadas de datasetINEI
columnas_originales_INEI=list(columnas_INEI.keys())
columnas_originales_ENUT_act=list(columnas_ENUT_act.keys())
columnas_originales_ENUT_dat=list(columnas_ENUT_dat.keys())
#columnas_originales_ENUT3=list(columnas_ENUT3.keys())

# Renombre de columnas
columnas_renombradas_INEI=list(columnas_INEI.values())
columnas_renombradas_ENUT_act=list(columnas_ENUT_act.values())
columnas_renombradas_ENUT_dat=list(columnas_ENUT_dat.values())
#columnas_renombradas_ENUT3=list(columnas_ENUT3.values())

# Columnas que deben tener valores numericos
columnas_to_numeric_INEI = ['EDAD','DEP_1','DEP_1E','IND_1','IND_1E','DEP_2','IND_2','DEP_2E','IND_2E','INGTOT','INGTOT_1','INGTOT_PLUS','HORAS_1','HORAS_2','HORAST','HORASTN']


# Credenciales de acceso a base de datos
import os
from dotenv import load_dotenv

load_dotenv()
usuario = os.getenv("DB_usuario")
password = os.getenv("DB_password")
host = os.getenv("DB_host")
puerto = os.getenv("DB_puerto")

url = f"mysql+pymysql://{usuario}:{password}@{host}:{puerto}"

