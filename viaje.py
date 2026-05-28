import requests
import urllib.parse

# Configuración de la API con tu llave
main_api = "https://graphhopper.com/api/1/route?"
key = "a5c0c64d-1ff2-4252-a479-2a7347faa8fe"

def obtener_coordenadas(ciudad, key):
    geocode_url = "https://graphhopper.com/api/1/geocode?"
    url = geocode_url + urllib.parse.urlencode({"q": ciudad, "limit": "1", "key": key})
    try:
        replydata = requests.get(url).json()
        if replydata['hits']:
            lat = replydata['hits'][0]['point']['lat']
            lng = replydata['hits'][0]['point']['lng']
            nombre = replydata['hits'][0]['name']
            pais = replydata['hits'][0].get('country', '')
            return lat, lng, f"{nombre}, {pais}"
    except Exception:
        pass
    return None

while True:
    print("\n" + "="*40)
    print("SISTEMA DE VIAJES (GraphHopper)")
    print("="*40)
    
    origen = input("Ciudad de Origen (o 's' para salir): ")
    if origen.lower() == 's': break
    destino = input("Ciudad de Destino: ")

    data_origen = obtener_coordenadas(origen, key)
    data_destino = obtener_coordenadas(destino, key)

    if data_origen and data_destino:
        print(f"\nDesde: {data_origen[2]}")
        print(f"Hasta: {data_destino[2]}")

        # Construcción manual de la URL para evitar errores de formato
        url_ruta = f"{main_api}point={data_origen[0]},{data_origen[1]}&point={data_destino[0]},{data_destino[1]}&vehicle=car&locale=es&key={key}"
        
        datos_ruta = requests.get(url_ruta).json()

        if "paths" in datos_ruta:
            path = datos_ruta["paths"][0]
            distancia_km = path["distance"] / 1000
            tiempo_ms = path["time"]
            
            # Cálculos
            horas = int(tiempo_ms / 3600000)
            minutos = int((tiempo_ms % 3600000) / 60000)
            consumo_litros = distancia_km / 12

            print("-" * 30)
            print(f"DISTANCIA: {distancia_km:.2f} km")
            print(f"DURACIÓN: {horas}h {minutos}m")
            print(f"COMBUSTIBLE (12km/L): {consumo_litros:.2f} L")
            print("-" * 30)

            print("\nNARRATIVA:")
            for instruccion in path["instructions"]:
                print(f"- {instruccion['text']} ({instruccion['distance']/1000:.2f} km)")
        else:
            print("Error de ruta:", datos_ruta.get("message", "No hay camino por carretera."))
    else:
        print("Error: No se encontraron las ciudades. Intenta ser más específico (ej: 'Santiago, Chile').")