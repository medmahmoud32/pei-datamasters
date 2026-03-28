from django.shortcuts import render

# Dans 'myapp/views.py'
from django.shortcuts import render, redirect
import pickle
import os
from joblib import load


import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
file_path = os.path.join(BASE_DIR, 'datamasters', 'model.pkl')

if os.path.exists(file_path):
    with open(file_path, 'rb') as file:
        model = pickle.load(file)
else:
    print(f"⚠️ Le fichier model.pkl est introuvable à l'emplacement : {file_path}")
    model = None  # ou gérer autrement



with open(file_path, 'rb') as file:
    loaded_model = pickle.load(file)


def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def prediction(request):
    if request.method == 'POST':
        MoisturePercentage_str = request.POST.get('MoisturePercentage')
        Humidity_str = request.POST.get('Humidity')
        Heatcelcius_str = request.POST.get('Heatcelcius')

        # Vérifier si les valeurs ne sont pas vides
        if MoisturePercentage_str and Humidity_str and Heatcelcius_str:
            MoisturePercentage = float(MoisturePercentage_str)
            Humidity = float(Humidity_str)
            Heatcelcius = float(Heatcelcius_str)

            # Faire la prédiction
            new_observation = [[MoisturePercentage, Humidity, Heatcelcius]]
            prediction = loaded_model.predict(new_observation)

            # Renvoyer le résultat à la page HTML
            return redirect('show_result', prediction=prediction[0])
        else:
            # Gérer le cas où des champs sont laissés vides
            error_message = "Veuillez remplir tous les champs du formulaire."
            return render(request, 'prediction.html', {'error_message': error_message})
    else:
        return render(request, 'prediction.html')

def show_result(request, prediction):
    return render(request, 'result.html', {'prediction': prediction})


from django.shortcuts import render
from .forms import ImageUploadForm
from keras.preprocessing import image
from PIL import Image
import joblib
import numpy as np
import os
import io

def predict_view(request):
    resultat = None
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            # Charger le modèle
            model_filename = r'N:\PEI1\datamasters\modele.joblib'
            with open(model_filename, 'rb') as file:
                model = joblib.load(file)

            # Traiter l'image uploadée
            img = form.cleaned_data['image']
            img = Image.open(io.BytesIO(img.read()))
            img = img.resize((224, 224))  # Redimensionner l'image
            img_array = image.img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)
            img_array /= 255.0  # Normalisation des pixels

            # Faire la prédiction
            prediction = model.predict(img_array)

            # Définir un seuil
            seuil = 0.5
            classe_predite = "malade" if prediction > seuil else "saine"
            probabilite = float(prediction[0][0])  # Convertir en float standard

            # Préparer le résultat pour l'affichage
            resultat = {
                'classe_predite': classe_predite,
                'probabilite': probabilite
            }
    else:
        form = ImageUploadForm()

    return render(request, 'predict.html', {'form': form, 'resultat': resultat})


# views.py
from django.shortcuts import render
from django.http import JsonResponse
from .forms import ImageUploadForm
from roboflow import Roboflow


def predict_image(request):
    api_key = "xb7tPMtqchMfMm0uN2xr"
    model_endpoint = "birds-detection-ei6da"
    version = "3"

    rf = Roboflow(api_key=api_key)

    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            image = form.cleaned_data['image']

            # Enregistrez temporairement l'image sur le serveur si nécessaire
            image_path = "temp_image.jpg"
            with open(image_path, 'wb') as f:
                for chunk in image.chunks():
                    f.write(chunk)

            # Effectuez la prédiction sur l'image
            project = rf.workspace().project(model_endpoint)
            model = project.version(version).model
            prediction_result = model.predict(image_path, confidence=40, overlap=30).json()

            # Supprimez l'image temporaire si nécessaire
            # Assurez-vous que cela ne compromet pas la prédiction ou d'autres fonctionnalités
            # dans votre application.
            # import os
            # os.remove(image_path)

            return JsonResponse(prediction_result)
    else:
        form = ImageUploadForm()

    return render(request, 'predict_image.html', {'form': form})


from django.http import HttpResponse
from threading import Thread

def detect_objects_real_time(request):
    # Fonction de génération d'images en continu avec détection d'objets
    def generate():
        # Remplacez cette logique par le code de votre détection en temps réel
        import subprocess
        subprocess.run(["python", "detect.py", "--weights", "yolov5s.pt", "--source", "0"])

    # Démarrer la détection dans un thread séparé pour ne pas bloquer la vue Django
    thread = Thread(target=generate)
    thread.daemon = True
    thread.start()

    # Retourner une réponse HTTP de succès
    return HttpResponse("Detection en temps réel des objets en cours...", status=200)

from django.shortcuts import render
from .models import iot_project
import pandas as pd

def homei(request):
    # Fetch all items from the iot_project model
    items = iot_project.objects.all().values()
    
    # Debugging: Print the raw queryset
    print("Raw Queryset:", list(items))

    # If there are no items, handle the empty queryset
    if not items:
        return render(request, 'index.html', context={'df': [], 'df1': []})

    # Create a DataFrame from the queryset
    df = pd.DataFrame(items)

    # Debugging: Print DataFrame columns and contents
    print("DataFrame columns:", df.columns)
    print("DataFrame contents:\n", df)

    # Check if 'date' column exists in the DataFrame
    if 'date' in df.columns:
        df1 = df['date'].astype(str).tolist()  # Convert datetime to string
    else:
        # Handle missing 'date' column
        df1 = []
        print("Error: 'date' column not found in DataFrame")

    # Check if 'humidity' column exists in the DataFrame
    if 'humidity' in df.columns:
        df_humidity = df['humidity'].tolist()
    else:
        # Handle missing 'humidity' column
        df_humidity = []
        print("Error: 'humidity' column not found in DataFrame")

    # Prepare the context dictionary
    mydict = {
        'df': df_humidity,
        'df1': df1
    }

    # Debug print statement
    print(f"mydict: {mydict}")

    # Render the template with the context
    return render(request, 'indexi.html', context=mydict)
