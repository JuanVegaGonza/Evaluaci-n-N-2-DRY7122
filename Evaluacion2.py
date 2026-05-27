import requests

# API KEY GraphHopper
API_KEY = "74736d04-d0eb-4711-b17c-dedd789079ad"

while True:

    print("\n==============================")
    print("Calculadora de Viajes")
    print("Presione 'q' para salir")
    print("==============================")

    origen = input("Ciudad de Origen: ")

    if origen.lower() == "q":
        print("Programa finalizado.")
        break

    destino = input("Ciudad de Destino: ")

    if destino.lower() == "q":
        print("Programa finalizado.")
        break

    # Geocoding origen
    geo_origen = requests.get(
        f"https://graphhopper.com/api/1/geocode?q={origen}&key={API_KEY}"
    ).json()

    # Geocoding destino
    geo_destino = requests.get(
        f"https://graphhopper.com/api/1/geocode?q={destino}&key={API_KEY}"
    ).json()

    try:

        lat1 = geo_origen["hits"][0]["point"]["lat"]
        lng1 = geo_origen["hits"][0]["point"]["lng"]

        lat2 = geo_destino["hits"][0]["point"]["lat"]
        lng2 = geo_destino["hits"][0]["point"]["lng"]

        # Ruta
        url = (
            "https://graphhopper.com/api/1/route?"
            f"point={lat1},{lng1}"
            f"&point={lat2},{lng2}"
            "&vehicle=car"
            "&locale=es"
            "&instructions=true"
            f"&key={API_KEY}"
        )

        data = requests.get(url).json()

        path = data["paths"][0]

        # Distancia km
        distancia = path["distance"] / 1000

        # Tiempo
        tiempo_ms = path["time"]

        segundos_totales = tiempo_ms / 1000

        horas = int(segundos_totales // 3600)
        minutos = int((segundos_totales % 3600) // 60)
        segundos = int(segundos_totales % 60)

        # Combustible estimado
        combustible = distancia / 12

        print("\n=================================")
        print(f"Viaje desde {origen} hasta {destino}")
        print("=================================")

        print(f"Distancia: {distancia:.2f} km")

        print(
            f"Duración: "
            f"{horas:.2f} horas, "
            f"{minutos:.2f} minutos y "
            f"{segundos:.2f} segundos"
        )

        print(f"Combustible requerido: {combustible:.2f} litros")

        print("\n===== NARRATIVA DEL VIAJE =====")

        for instruccion in path["instructions"]:

            texto = instruccion["text"]

            dist = instruccion["distance"] / 1000

            print(f"{texto} ({dist:.2f} km)")

        print("=================================\n")

    except:

        print("Error: ciudades no válidas.")