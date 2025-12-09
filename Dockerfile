# Étape 1: Utiliser une image Python officielle comme base
FROM python:3.9-slim

# Étape 2: Définir le répertoire de travail dans le conteneur
WORKDIR /app

# Étape 3: Copier le fichier des dépendances et les installer
# Ceci est fait en premier pour profiter de la mise en cache de Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Étape 4: Générer le code gRPC à partir du fichier .proto
COPY weather.proto .
RUN python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. weather.proto

# Étape 5: Copier le reste du code de l'application
COPY . .

# La commande par défaut sera spécifiée dans docker-compose.yml