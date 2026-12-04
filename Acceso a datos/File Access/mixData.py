"""
Crea un archivo txt llamado orders con datos aleatorios con el siguiente formato: Id,cliente,encargado
Crea un archivo csv llamado order_details con datos aleatorios con el siguiente formato: Id,idOrder,cantidad,productoId
Crea un archivo json llamado product con datos aleatorios con el siguiente formato: Id,nombre,precio

Devolvedme por cada producto con su nombre, el número de orders, y el importe gastado por todas las orders (precio * cantidad de linea)
"""

from faker import Faker
import random
import csv
import os
import uuid
fake = Faker()
import json

def create_json_file(filename, numRows):
    listaIds=[]
    try:
        data=[]
        for i in range(numRows):
            newId=uuid.uuid4().__str__()
            listaIds.append(newId)
            data.append(
                {
                    "id":newId,
                    "nombre": fake.word(),
                    "precio": random.uniform(0,1000)
                }
            )

        with open(filename, 'w') as file:
            json.dump(data, file, indent=3)

    except Exception as e:
            print(e)
    return listaIds

def createTxt_file(filename,numRows):
    listaIds=[]
    try:
        fila=""
        with open(filename, 'w') as f:
            for i in range(numRows):
                newId=uuid.uuid4().__str__()
                listaIds.append(newId)
                fila=newId+','+fake.name_nonbinary()+',' +fake.name_female()
                print(fila, file=f)
    except Exception as e:
        print(e)
    return listaIds

def create_csv_file(filename,numRows,listaIdsOrder,listaIdsProduct):
    try:
        data=[["Id","IdOrder","Cantidad","ProductoId"]]
        for i in range(numRows):
            data.append([uuid.uuid4().__str__(),
                         listaIdsOrder[random.randint(0,len(listaIdsOrder)-1)],
                         random.randint(0,20),
                         listaIdsProduct[random.randint(0,len(listaIdsProduct)-1)]
                        ])

        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(data)

        print(f"Created {filename}")
    except Exception as e:
         print(e)

def readTxt(filaname):
    try:
        with open(filaname, 'r') as f:
            return f.readlines()
    except Exception as e:
        print (e)
    return []

def read_csv_file(filename):
    lineasCSV=[]
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            lineasCSV.append(row)
    return lineasCSV

def read_json_file(filename):
    try:
        with open(filename, 'r') as file:
            data = json.load(file)
            return data
    except Exception as e:
        return None


numAleatorioOrder=random.randint(10,500)
numAleatorioDetails=random.randint(10,500)
numAleatorioProducts=random.randint(10,500)


listaIdsOrder=createTxt_file("orders.txt",numAleatorioOrder)
listaIdsProduct=create_json_file("products.json",numAleatorioProducts)
create_csv_file("order_details.csv",numAleatorioDetails,listaIdsOrder,listaIdsProduct)

#Devolvedme por cada producto con su nombre, el número de orders, y el importe gastado por todas las orders (precio * cantidad de linea)
fileTxt=readTxt("orders.txt")
fileCSV=read_csv_file("order_details.csv")
fileJSON=read_json_file("products.json")

for filaProduct in fileJSON:
    importe=0
    listaOrderByProduct=[]
    for lineaOrderDetails in fileCSV:
        if (filaProduct["id"]==lineaOrderDetails[3]):
            importe=filaProduct["precio"]*int(lineaOrderDetails[2])
            if (lineaOrderDetails[1] in listaOrderByProduct):
                continue
            listaOrderByProduct.append(lineaOrderDetails[1])
    print("El producto "+ filaProduct["nombre"]+ " tiene " + len(listaOrderByProduct).__str__()+" número de orders y " + importe.__str__()+ " de importe")