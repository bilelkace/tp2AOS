import grpc
import itertools

# Importer les classes générées
import weather_pb2
import weather_pb2_grpc

def run():
    # Liste des adresses des serveurs
    server_addresses = [
    "serveur1:50051",
    "serveur2:50052"
]

    # Créer un itérateur qui boucle indéfiniment sur la liste (Round-Robin)
    server_cycle = itertools.cycle(server_addresses)

    print("Client démarré. Envoi de 10 requêtes avec load balancing...")

    # Envoyer 10 requêtes pour démontrer le load balancing
    for i in range(1, 11):
        # Obtenir l'adresse du prochain serveur à contacter
        target_server = next(server_cycle)
        
        try:
            # Établir une connexion non sécurisée avec le serveur cible
            with grpc.insecure_channel(target_server) as channel:
                # Créer un stub (client)
                stub = weather_pb2_grpc.WeatherServiceStub(channel)
                
                # Créer la requête
                request = weather_pb2.CityRequest(city="Tunis")
                
                # Appeler la méthode RPC
                response = stub.GetTemperature(request)
                
                # Afficher le résultat
                print(f"Requête {i} → {target_server} → {response.city} {response.temperature}°C")

        except grpc.RpcError as e:
            print(f"Requête {i} → {target_server} → ERREUR: Impossible de contacter le serveur. {e.details()}")

if __name__ == '__main__':
    run()