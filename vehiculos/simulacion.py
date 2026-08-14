from faker import faker
import random

def simular_vehiculos():
    fake=faker("es_CO")
    
    #generando semillas para simular
    placas=["aucd455","cal322","fal879","run766","pel093"]
    topo_vehiculos=["bus","taxi","moto","biscicleta","avion"]
    marcas==["mazda","renault","akt","dynamo","avianca"]
    modelo_años=["1992","1995","2000","2015","2026"]
    capacidad_kgms=["10000kgms","90kgms","6ton","14ton","700kgms"]
    kilometrajes=["300","1500","356","200000","1099999"]
    soat_vigentes=["3","1","16","300","75"]
    estados=["vigente","vencido","","",""]
    
    #creando la lista global
    vehiculos=[]
    for i in range(800):
        vehiculo={
            "id":ramdom.randint(1,1000),
            "placa":random.choise(placas)
            "tipo_vehiculo":random.choise(tipo_vehiculos)
            "marca":random.choise(marcas)
            "modelo_año":random.choise(modelo_años)
            "capacidad_kg":random.choise(capacidad_kgms)
            "kilometraje":random.choise(kilometrajes)
            "soat_vigente":random.choise(soat_vigentes)
            "estado":random.choise(estados)
            
        }
    
   
    
    #id
    #placa
    #tipo_vehiculo
    #marca
    #modelo_año
    #capacidad_kg
    #kilometraje
    #fecha_ultimo_mantenimiento (faker)
    #soat_vigente
    #estado