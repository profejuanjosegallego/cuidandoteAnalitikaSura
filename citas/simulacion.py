from faker import Faker
import random

def simular_citas():
    fake=Faker("es_CO")

    #generando semillas para simular
    codigos_citas=["C187","B165","A123","E454","C234"]
    documentos_pacientes=["11232039745","10293864537","112320347684","1023867954","6879879854"]
    horas_citas=["08:00","09:30","10:00","14:00","15:30"]
    especialidades=["Medicina General","Pediatría","Cardiología","Dermatología","Odontología"]
    modalidades=["Presencial","Virtual","Presencial","Virtual","Presencial"]
    estados=["Programada","Confirmada","Cancelada","Completada","Pendiente"]
    duraciones_min=[30,45,60,30,45]
    motivos=["Consulta de rutina","Dolor de cabeza","Control médico","Dolor abdominal","Seguimiento de tratamiento"]

    #creando la lista global
    citas=[]
    for i in range(800):
        cita={
            "id":random.randint(1,1000),
            "codigo_cita":random.choice(codigos_citas),
            "documento_paciente":random.choice(documentos_pacientes),
            "hora_cita":random.choice(horas_citas),
            "especialidad":random.choice(documentos_pacientes),
            "modalidad":random.choice(modalidades),
            "estado":random.choice(estados),
            "duracion_min":random.choice(duraciones_min),
            "motivo":random.choice(motivos)

        }
        citas.append(cita)
    return(citas)



    #id
    #codigo_cita
    #documento_paciente
    #fecha_cita (faker)
    #hora_cita 
    #especialidad
    #modalidad
    #estado
    #duracion_min 
    #motivo