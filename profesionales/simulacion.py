from faker import Faker
import random

def simular_profesionales():
    fake=Faker("es_CO")

    #Generando semillas para simular
    documentos = ["1456135984","1136456985","1365425788","1136954786","1145894356"]
    especialidades = ["Medicina General","Enfermería","Auxiliar de Enfermería","Fisioterapia","Terapia Respiratoria"]
    tipos_contrato = ["Indefinido","Término Fijo","Prestación de Servicios"]
    ciudades = ["Bogotá","Medellín","Cali","Barranquilla","Cartagena"]
    anos_experiencia = ["1","2","3","4","5","6","7","8","9","10"]
    tarifas_hora = ["50000","60000","70000","80000","90000","100000"]
    activos = [True,False]

    #creando la lista global
    profesionales = []
    for i in range(800):
        profesional = {
            "id":random.randint(1,1000),
            "documento":random.choice(documentos),
            "especialidad":random.choice(especialidades),
            "tipo_contrato":random.choice(tipos_contrato),
            "ciudad":random.choice(ciudades),
            "anos_experiencia":random.choice(anos_experiencia),
            "tarifa_hora":random.choice(tarifas_hora),
            "activo":random.choice(activos)
        }
        profesionales.append(profesional)
    return profesionales

    # id
    # documento
    # nombre_completo (faker)
    # especialidad
    # tipo_contrato
    # ciudad
    # fecha_ingreso (faker)
    # anos_experiencia
    # tarifa_hora
    # activo