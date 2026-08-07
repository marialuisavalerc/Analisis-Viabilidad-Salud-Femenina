import pandas as pd
import numpy as np
from config import columnas_originales_INEI, columnas_renombradas_INEI, columnas_to_numeric_INEI
from config import columnas_originales_ENUT_act,columnas_renombradas_ENUT_act
from config import columnas_originales_ENUT_dat, columnas_renombradas_ENUT_dat



# 2. ------------------------ETL - Transform---------------------


def transformar_INEI(df_inei):
    """ Transformacion de datos INEI"""
    if df_inei.empty:
        print("Transformación de datos incompleta: No se encontraron datos")
        return df_inei
    
    else:
        ## Seleccion de columnas del datasetINEI
        df_copy = df_inei.copy()
        df = df_copy[columnas_originales_INEI]

        ## Renombre de columnas
        df.columns = columnas_renombradas_INEI

        ##Convertir columnas_str a numeric (evitar NaN con fillna(0))
        df[columnas_to_numeric_INEI] = df[columnas_to_numeric_INEI].apply(pd.to_numeric, errors='coerce')
        df[columnas_to_numeric_INEI] = df[columnas_to_numeric_INEI].fillna(0)
        df[columnas_to_numeric_INEI] = df[columnas_to_numeric_INEI].astype(int)


        ## Diccionario de valores
        mes = {3:"Marzo",
            4:"Abril",
            5:"Mayo"}
        rol_hogar = {1:"Jefe",
                    2:"Esposo/a",
                    3:"Hijo/a",
                    4:"Yerno/Nuera",
                    5:"Nieto/a",
                    6:"Padre/Madre",
                    7:"Hermano/a",
                    8:"Pariente",
                    9:"Trabajador/a",
                    10:"Pensionista",
                    11:"No Pariente"}
        sexo = {1:"M",
                2:"F"}
        experiencia = {"1":"Si",
                    "2":"No"}
        ocupacion = {"1":"Ocupado",
                    "2":"Desocupado",
                    "3":"Oculto",
                    "4":"Inactivo"}

        ## Reemplazo de valores
        df['MES'] = df['MES'].replace(mes)
        df['ROL_HOGAR'] = df['ROL_HOGAR'].replace(rol_hogar)
        df['SEXO'] = df['SEXO'].replace(sexo)
        df['CON_EXP'] = df['CON_EXP'].replace(experiencia)
        df['OCUPACION'] = df['OCUPACION'].replace(ocupacion)

        df['MES'] = df['MES'].astype(str)
        df['ROL_HOGAR'] = df['ROL_HOGAR'].astype(str)
        df['SEXO'] = df['SEXO'].astype(str)


        ## Ordenar
        df.sort_values(by='INGTOT_PLUS',ascending=False, ignore_index=True ,inplace=True)

        ## Encabezado en minuscula - para SQL
        df.columns = df.columns.str.lower()

        print('Trasformación de datos completada')
        return df





def transformar_ENUT_actividad(df_enut):
    """ Transformacion de datos ENUT - actividades"""

    if df_enut.empty:
        print("Transformación de datos incompleta: No se encontraron datos")
        return df_enut
    else:
        ## Seleccion de columnas del datasetENUT
        df_copy = df_enut.copy()
        df = df_copy[columnas_originales_ENUT_act]

        ## Renombre de columnas
        df.columns = columnas_renombradas_ENUT_act

        ## Filtro departamento Lima Metropolitana y Callao
        df = df[(df['DEPART']== 'LIMA')|(df['DEPART']== 'CALLAO')]
        df_filt = df[(df['PROV']== 'LIMA')|(df['PROV']== 'CALLAO')]

        ## Nueva columna minutos
        df_filt['MINUTOS'] = 10
        
        ## Tabla tranformada. Des-pivotar los cod de la semana
        df_melt = pd.melt(df_filt, 
                            id_vars= ['ID','HOGAR','NUM_PER','DEPART','PROV','ESTADO_CIVIL','HORA_ID','MINUTOS'],
                            value_vars= ['COD_LUN_VIE_1','COD_LUN_VIE_2','COD_LUN_VIE_3','COD_SAB_1','COD_SAB_2','COD_SAB_3','COD_DOM_1','COD_DOM_2','COD_DOM_3','OBS'],
                            var_name='DIA',
                            value_name='COD_ACT')
        
        ## Suma de minutos por actividad
        df_group = df_melt.groupby(['ID','HOGAR','NUM_PER','DEPART','PROV','ESTADO_CIVIL','HORA_ID','DIA','COD_ACT']).agg(MIN_T=('MINUTOS','sum')).reset_index()
        

        ## De acuerdo a la tabla de 'Clasificación de actividades de uso del tiempo para America Latina y el Caribe'
        ## Categorizando COD_ACT
        cod_act_categoria = {
            'trabajo remunerado TR': ['111','112','113'],
            'trabajo no remunerado TNR': ['114','12'],
            'tiempo para trabajo NR': ['13','14','10'],
            'actividad NR': ['2'],
            'trabajo hogar NR':['3','4'],
            'trabajo para otro hogar NR': ['5'],
            'actividad personal NR':['6','71','72','73','8'],
            'deporte ejercicio NR': ['74'],
            'cuido personal salud NR':['91'],
            'comer dormir NR': ['92']
        }

        ## Nueva columna 'ACT' con categorias
        cod_act = list(df_group['COD_ACT'])
        cod_act_new =[]

        for cod in cod_act:
            for categoria,lista in cod_act_categoria.items():
                if cod.startswith(tuple(lista)):
                    cod_act_new.append(categoria)
                    break
            else:
                cod_act_new.append(cod)

        df_group['ACT'] = cod_act_new
        df_group = df_group.drop(columns=['COD_ACT'])
        
        ## Suma de minutos por actividad
        df_resum = df_group.groupby(['ID','HOGAR','NUM_PER','DEPART','PROV','ESTADO_CIVIL','DIA','ACT']).agg(MIN=('MIN_T','sum')).reset_index()

        
        ## Retiro de filas donde la valores en 'ACT' sean NaN (vacios)
        regex_espacio = r'^\s*$'
        df_resum['ACT'] = df_resum['ACT'].replace(regex_espacio, np.nan, regex=True)
        df_resum = df_resum.dropna(subset=['ACT'])

        
        ## Diccionario de valores
        estado_civil = {
            '1':'Conviviente',
            '2':'Casado/a',
            '3':'Viudo/a',
            '4':'Divorciado/a',
            '5':'Separado/a',
            '6':'Soltero/a'
        }

        ## Reemplazo de valores
        df_resum['ESTADO_CIVIL'] = df_resum['ESTADO_CIVIL'].replace(estado_civil)

        ## Encabezado en minuscula - para SQL
        df_resum.columns = df_resum.columns.str.lower() 

        print('Trasformación de datos completada')
        return df_resum





def transformar_ENUT_datos(df_enut):
    """ Transformacion de datos ENUT -datos"""

    if df_enut.empty:
        print("Transformación de datos incompleta: No se encontraron datos")
        return df_enut
    else:
        ## Seleccion de columnas del datasetENUT
        df_copy = df_enut.copy()
        df = df_copy[columnas_originales_ENUT_dat]

        ## Renombre de columnas
        df.columns = columnas_renombradas_ENUT_dat

        ## Filtro departamento Lima Metropolitana y Callao
        df = df[(df['DEPART']== 'LIMA')|(df['DEPART']== 'CALLAO')]
        df_filt = df[(df['PROV']== 'LIMA')|(df['PROV']== 'CALLAO')]
        
        ## Cambio de variables float,str a int
        df_filt['ID'] = df_filt['ID'].astype(int)
        df_filt['HOGAR'] = df_filt['HOGAR'].astype(int)
        df_filt['NUM_PER'] = df_filt['NUM_PER'].astype(int)
        df_filt['UBIGEO'] = df_filt['UBIGEO'].astype(int)

        ## Reemplazo de valores vacios en 'EDAD' por 0
        regex_espacio = r'^\s*$'
        df_filt['EDAD'] = df_filt['EDAD'].replace(regex_espacio, np.nan, regex=True)
        df_filt['EDAD'] = df_filt['EDAD'].fillna(0).astype(int)

        ## Diccionario de valores
        sexo = {"1":"M",
                "2":"F"}

        ## Reemplazo de valores
        df_filt['SEXO'] = df_filt['SEXO'].replace(sexo)

        ## Encabezado en minuscula - para SQL
        df_filt.columns = df_filt.columns.str.lower()
        
        print('Trasformación de datos completada')
        return df_filt




    

        




