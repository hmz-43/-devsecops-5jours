# 1. On part d'une image qui contient deja Python
FROM python:3.12

# 2. On travaille dans le dossier /app du conteneur
WORKDIR /app

# 3. On copie la liste des pieces puis on les installe
COPY requirements.txt .
RUN pip install -r requirements.txt

# 4. On copie le reste du code
COPY . .

# 5. Le port et la commande de demarrage
EXPOSE 5000
CMD ["python", "app.py"]
