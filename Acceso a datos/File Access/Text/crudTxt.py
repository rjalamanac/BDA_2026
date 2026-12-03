from faker import Faker
import random
import os
fake = Faker()


numAleatorio=random.randint(10,500)


fila=""
for i in range(numAleatorio):
    fila="Nombre: " + fake.name_female()
    with open('spamspam.txt', 'a') as f:
        print(fila, file=f)

#Para archivos grandes
with open('spamspam.txt', 'r') as f:
    for linea in f:
       print (linea)

#Para archivos pequeños
with open('spamspam.txt', 'r') as f:
    lineas=f.readlines()
    for linea in lineas:
        print(linea)


#Modifica las lineas cuyo nombre empieza por m o n.
with open('spamspam.txt', 'r') as f:
    with open('spamspam_v1.txt', 'w') as fnew:
        for linea in f:
                 if (linea.lower().startswith("nombre: m") or linea.lower().startswith("nombre: n")):
                    print("DELETE", file=fnew)                    
                 else:
                    fnew.write(linea)

with open('spamspam.txt', 'w') as f:
    with open('spamspam_v1.txt', 'r') as fnew:
        for linea in fnew:
            f.write(linea)


os.remove("spamspam_v1.txt")


numAleatorio=random.randint(10,500)
fila=""
for i in range(numAleatorio):
    fila="Nombre: " + fake.name_female() +"; Apellidos"+fake.last_name_pair
    with open('spamspam.txt', 'a') as f:
        print(fila, file=f)