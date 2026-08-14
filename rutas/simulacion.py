from faker import Faker
import random

def simular_rutas():
    fake=Faker("es_CO")
    
    #generando semillas para simular
    codigos_rutas=["123","234","345","456","567"]
    zonas=["barrio nuevo","alto de boqueron","san pedro","san isidro";"san tiago"]
    num_paradas=["1","3","5","7","9"]
    distancias_km=["10","20","30","40","50"]
    combustible_galones=["1","2","4","8","16"]
    estados_rutas=["Activo","Inactivo","Suspendido"]
    
    #creando la lista global
    
    rutas=[]
    for i in range(800):
        ruta={
            "id":random.randint(1,1000),
            "codigo_ruta":random.choice(codigos_rutas),
            "zona":random.choice(zonas),
            "num_parada":random.choice(num_paradas),
            "distancia_km":random.choice(distancias_km),
            "combustible_galon":random.choice(combustible_galones),
            "estado_ruta":random.choice(estados_rutas)
        }
    
    
    #id
    #codigo_ruta
    #fecha (faker)
    #zona
    #hora_inicio (faker)
    #hora_fin (faker)
    #num_paradas
    #distancia_km
    #combustible_galones
    #estado_ruta