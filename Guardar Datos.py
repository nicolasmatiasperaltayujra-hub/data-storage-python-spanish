with open("dataset_casas.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Casa 1: 3 habitaciones, 2 baños, 150 m²\n")
    archivo.write("Casa 2: 4 habitaciones, 3 baños, 200 m²\n")
    archivo.write("Casa 3: 2 habitaciones, 1 baño, 100 m²\n")
with open("dataset_casas.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        print(linea.strip(',\n'))