import csv
import os
import random
from faker import Faker

fake = Faker()

# Function to create a new CSV file with sample data
def create_csv_file(filename):
    try:
        numAleatorio=random.randint(10,500)
        data=[["Name", "Age", "City","Phone"]]
        for i in range(numAleatorio):
            data.append([fake.name_female(),fake.date_of_birth(),fake.address(),fake.phone_number()])

        with open(filename, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerows(data)

        print(f"Created {filename}")
    except Exception as e:
         print(e)

# Function to read and display the content of a CSV file
def read_csv_file(filename):
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

# Function to modify a CSV file by adding a new row
def modify_csv_file(filename, new_data):
    with open(filename, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(new_data)
    print(f"Modified {filename} by adding a new row")

# Function to delete a CSV file
def delete_csv_file(filename):
    if os.path.exists(filename):
        os.remove(filename)
        print(f"Deleted {filename}")
    else:
        print(f"{filename} does not exist.")

# Function to override a CSV file with new data
def override_csv_file(filename, new_data):
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(new_data)
    print(f"Overridden {filename} with new data")


try:
    create_csv_file("sample.csv")
    read_csv_file("sample.csv")
    modify_csv_file("sample.csv", ["David", 28, "Houston"])
    read_csv_file("sample.csv")
    override_csv_file("sample.csv", [["Eve", 40, "San Francisco"]])
    read_csv_file("sample.csv")
    delete_csv_file("sample.csv")
except Exception as e:
    print(e)

