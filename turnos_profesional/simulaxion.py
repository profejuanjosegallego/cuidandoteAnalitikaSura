from faker import Faker 
import random

def simular_turnos_profesionales():
    fake=Faker("es_CO")



    #Generando semillas para simular 
    codigos =  ["33kk","44jj","0002k","8282i","3332232"]
    horas_inicio = ["06:00","09:00","10:00","11:00","12:00"]
    horas_fin = ["18:00","20:00","21:00","22:00","00:00"]
    turnos = ["T1","T2","T3","T4"]
    horas_programadas = ["3","5","8","9"]
    horas_ejecutadas = ["3","5","8","9"]
    sedes = ["Prado centro","Barrio Antioquia","Bronx"]
    estados = [True , False]



    #Creando lista global
    turnos_profesionales = []
    for i in range(800):
        usuario={
            "id":random.randint(1,1000),
            "codigo":random.choice(codigos),
            "hora_inicio":random.choice(horas_inicio),
            "hora_fin":random.choice(horas_fin),
            "turno":random.choice(turnos),
            "hora_programada":random.choice(horas_programadas),
            "hora_ejecutada":random.choice(horas_ejecutadas),
            "sede":random.choice(sedes),
            "estado":random.choice(estados)
        }
