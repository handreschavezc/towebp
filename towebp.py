from PIL import Image
import os

def convertir_a_webp(directorio_entrada, directorio_salida, formato_origen):
    if not os.path.exists(directorio_salida):
        os.makedirs(directorio_salida)

    for archivo in os.listdir(directorio_entrada):
        print("Archivo:", archivo)
        if archivo.lower().endswith(f".{formato_origen}"):
            ruta_entrada = os.path.join(directorio_entrada, archivo)
            nombre_base = os.path.splitext(archivo)[0]
            ruta_salida = os.path.join(directorio_salida, f"{nombre_base}.webp")
            print("Convirtiendo:", archivo)
            try:
                with Image.open(ruta_entrada) as img:
                    img.save(ruta_salida, "webp", quality=15)
                    print(f"Convertido: {archivo} -> {nombre_base}.webp")
            except Exception as e:
                print(f"Error al convertir {archivo}: {e}")
        else:
            print(f"Saltando archivo no compatible: {archivo}")

def menu():
    print("Seleccione el formato de imagen de origen:")
    print("1. PNG")
    print("2. JPG")
    print("3. JPEG")
    opcion = input("Ingrese el número de la opción: ")

    if opcion == "1":
        formato_origen = "png"
        directorio_entrada ="imagenes_png"
    elif opcion == "2":
        formato_origen = "jpg"
        directorio_entrada ="imagenes_jpeg"
    elif opcion == "3":
        formato_origen = "jpeg"
        directorio_entrada ="imagenes_jpeg"
    else:
        print("Opción no válida. Saliendo...")
        return

    #directorio_entrada = input("Ingrese el directorio de entrada: ")
    #directorio_salida = input("Ingrese el directorio de salida: ")
    directorio_salida = "imagenes_webp"
    convertir_a_webp(directorio_entrada, directorio_salida, formato_origen)

# Ejecutar el menú
if __name__ == "__main__":
    menu()

#python3 -m venv path/to/venv
#source path/to/venv/bin/activate