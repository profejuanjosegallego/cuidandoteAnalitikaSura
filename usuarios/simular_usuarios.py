from faker import Faker
import random

fake=Faker("es_CO")

categorias=["medico general","enfermera jefe","auxiliar enfermeria","conductor","terapeuta respiratorio"]

usuarios=[]
for i in range (800):
    usuario={
        "id":random.randint(1,1000),
        "nombre":fake.name(),
        "correo":fake.email(),
        "fecha":fake.date_between(start_date="-2y",end_date="today"),
        "categoria":random.choice(categorias)
    }
    usuarios.append(usuario)

print(usuarios)
