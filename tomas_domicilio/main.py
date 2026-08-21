import pandas as pd

from tomas_domicilio.simulacion import simular_tomas_domicilio

#creando un dataframe para los datos simulados 
tomas_domicilio=simular_tomas_domicilio
data_frame_original=pd.DataFrame(tomas_domicilio)