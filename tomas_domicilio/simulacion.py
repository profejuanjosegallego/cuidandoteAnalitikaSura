from faker import Faker
import random 

def simular_tomas_domicilio():
    fake=Faker("es_CO")

    #Generando semillas para simular 
    codigos_muestra=["MUE-2026-0001","MUE-2026-0002","MUE-2026-0003","MUE-2026-0004","MUE-2026-0005"]
    horas_llegada=["07:30","08:15","09:00","10:30","11:45"]
    horas_salida=["07:50","08:40","09:30","11:00","12:15"]
    direcciones=["Calle 10 # 20-30","Carrera 45 # 12-15","Calle 50 # 30-25","Carrera 25 # 40-18","Calle 80 # 15-42"]
    zonas=["Norte","Sur","Centro","Occidente","Oriente"]
    intentos=[1,1,2,1,3]
    resultados_visita=["muestra tomada","muestra tomada","paciente ausente","direccion incorrecta","muestra tomada"]

    #Creando la lista global 
    tomas_domicilios=[]
    for i in range(800):
        toma_domicilio={
            "id":random.randint(1,1000),
            "codigo_muestra":random.choice(codigos_muestra),
            "hora_llegada":random.choice(horas_llegada),
            "hora_salida":random.choice(horas_salida),
            "direccion":random.choice(direcciones),
            "zona":random.choice(zonas),
            "intento":random.choice(intentos),
            "resultado_visita":random.choice(resultados_visita)
        }
        tomas_domicilios.append(toma_domicilio)
    return tomas_domicilios

    #id
    #codigo_muestra
    #flebotomista (faker)
    #fecha_visita (faker)
    #hora_llegada
    #hora_salida
    #direccion
    #zona
    #intentos
    #resultado_visita
    