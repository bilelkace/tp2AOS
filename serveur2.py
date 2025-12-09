import grpc
from concurrent import futures
import time

# Importer les classes générées
import weather_pb2
import weather_pb2_grpc

# Implémentation du service
class WeatherServicer(weather_pb2_grpc.WeatherServiceServicer):
    def GetTemperature(self, request, context):
        print(f"✅ Reçu une requête pour la ville de {request.city} sur le serveur 2 (Port 50052)")
        # Toujours retourner 26.0°C
        return weather_pb2.TemperatureResponse(city=request.city, temperature=26.0)

# Fonction pour démarrer le serveur
def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    weather_pb2_grpc.add_WeatherServiceServicer_to_server(WeatherServicer(), server)
    server.add_insecure_port('0.0.0.0:50052')
    server.start()
    print("🚀 Serveur 2 démarré sur le port 50052.")
    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)

if __name__ == '__main__':
    serve()