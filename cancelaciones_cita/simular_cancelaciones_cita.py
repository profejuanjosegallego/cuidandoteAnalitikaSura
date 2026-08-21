from faker import Faker
import random

def simular_cancelaciones_cita():
    fake = Faker("es_CO")

    #Generando semillas para simular

    codigos = ["fd79ds79","svadsf97s","sfad79s","svasf797ss","momi4535"]
    motivos = ["Urgencia","Cambio de planes","Ya no lo necesito","Problemas de tiempo","Encontré otra opción"]
    horas = [1, 2, 4, 8, 12, 24, 48, 72]
    reprogramadas = [True, False]
    costos = [0, 10000, 25000, 50000, 75000, 100000]
    observaciones = ["Cancelación solicitada por el usuario","Se presentó una urgencia","Cambio de planes","No puede asistir en la fecha programada","Se solicita reprogramación","Cancelación por motivos personales"]

    #creando la lista global

    cancelaciones_cita = []
    for i in range(800):
        cancelacion_cita = {
            "id": random.randint(1,1000),
            "codigo": random.choice(codigos),
            "motivo": random.choice(motivos),
            "hora": random.choice(horas),
            "cancelador": fake.name(),
            "reprogramada": random.choice(reprogramadas),
            "fecha": fake.date_between(start_date="-2y",end_date="today"),
            "fecha_dos": fake.date_between(start_date="-2y",end_date="today"),
            "costo": random.choice(costos),
            "observacion": random.choice(observaciones)
        }
        cancelaciones_cita.append(cancelacion_cita)
    return(cancelaciones_cita)



    #id
    #codigo_cita
    #fecha_cancelacion (faker)
    #motivo_cancelacion
    #cancelado_por (faker)
    #horas_antelacion
    #reprogramada
    #nueva_fecha (faker)
    #costo_asumido
    #observacion


