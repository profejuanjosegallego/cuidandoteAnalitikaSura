import pandas as pd

from cancelaciones_cita.simular_cancelaciones_cita import simular_cancelaciones_cita

#Creando dataframe para los datos simulados
cancelaciones_cita = simular_cancelaciones_cita

data_frame_original = pd.DataFrame(cancelaciones_cita)

