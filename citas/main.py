import pandas as pd

from citas.simulacion import simular_citas

#creando un dataframe para los datos simulados
citas=simular_citas(800)
data_frame_original=pd.DataFrame(citas)