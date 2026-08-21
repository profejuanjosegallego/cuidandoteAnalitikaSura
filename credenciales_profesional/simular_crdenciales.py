from faker import Faker
import random

def simular_credenciales_profesional():
    fake=Faker("es_CO")

    #Generando semillas para simular
    codigos=["001A","002B","003C","004D","005E"]
    tipos_credenciales=["Identidad","Acceso a la red","Dispositivo","Aplicación","Seguridad"]
    entidades_emisoras=["CopBelen","CopPoblado","CopEnvigado","CopAmericas","CopSabaneta"]
    numeros_registros=["10001","10002","10003","10004","10005"]
    estados_verificaciones=["Activo","Inactivo","Activo","Inactivo","Inactivo"]
    vigentes=[True,False]
    observaciones=["Mala atención","Muy buena atención","Mal servicio","Rapido servicio","Mucho papeleo"]

    #Creando la lista global
    credenciales_profesionales=[]
    for i in range(800):
        credencial_profesional={
            "id":random.randint(1,1000),
            "codigo_profesional":random.choice(codigos),
            "tipo_credencial":random.choice(tipos_credenciales),
            "entidad_emisora":random.choice(entidades_emisoras),
            "numero_registro":random.choice(numeros_registros),
            "estado_verificacion":random.choice(estados_verificaciones),
            "vigente":random.choice(vigentes),
            "observación":random.choice(observaciones)
        }
        credenciales_profesionales.append(credencial_profesional)
    return(credenciales_profesionales)

    #id
    #codigo_profesional 
    #tipo_credencial
    #entidad_emisora
    #fecha_expedicion (faker)
    #fecha_vencimiento (faker)
    #numero_registro
    #estado_verificacion
    #vigente
    #observacion