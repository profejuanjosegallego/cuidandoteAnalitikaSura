from faker import Faker
import random

def simular_inventario_bodega():
    fake=Faker("es_CO")




    #Generando semillaspara simular
    codigos_insumos=["G91","L67","T35","S28","C14"]
    bodegas=["Bodega A","Bodega B","Bodega C","Bodega D","Bodega E"]
    lotes=["56","57","58","59","60"]
    cantidades_disponibles=["20","35","28","32","40"]
    cantidades_reservadas=["10","16","8","15","20"]
    ubicaciones=["Medellín","Bogotá","Pereira","Cali","Bucaramanga"]
    estados=["disponible","no disponible","en transito","reservado"]

    #creando la lista global
    inventarios_bodegas=[]
    for i in range(800):
        inventario_bodega={
            "id":random.randint(1,1000),
            "codigo_insumo":random.choice(codigos_insumos),
            "bodega":random.choice(bodegas),
            "lote":random.choice(lotes),
            "cantidad_dsiponible":random.choice(cantidades_disponibles),
            "cantidad_reservada":random.choice(cantidades_reservadas),
            "ubicacion":random.choice(ubicaciones),
            "estado":random.choice(estados),
        }

    #id
    #codigo_insumo
    #bodega
    #lote
    #cantidad_disponible
    #cantidad_reservada
    #fecha_vencimiento (faker)
    #ubicacion
    #fecha_ultimo_conteo (faker)
    #estado
