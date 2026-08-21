import pandas as pd

from profesionales.simulacion import simular_profesionales

#creando un dataframe para los datos simulados

profesionales = simular_profesionales(800)
data_frame_original = pd.DataFrame(profesionales)