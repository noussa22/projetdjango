import pyrebase
import json 
from datetime import datetime
import firebase_admin
from firebase_admin import credentials, firestore
import ast

firebase_config={
    "apiKey": "AIzaSyC2DE2T8HiyUhZb2m1qo9nDy4wdpAsG60o",
    "authDomain": "django-iot-45b09.firebaseapp.com",
    "databaseURL": "https://django-iot-45b09-default-rtdb.europe-west1.firebasedatabase.app",
    "projectId": "django-iot-45b09",
    "storageBucket": "django-iot-45b09.firebasestorage.app",
    "messagingSenderId": "533781124885",
    "appId": "1:533781124885:web:bb754dc0f32508abc4fb1c"

}


# Initialisations
firebase = pyrebase.initialize_app(firebase_config)
database = firebase.database()

cred = credentials.Certificate(r"D:\projects_iot\projects\secret\django-iot-45b09-firebase-adminsdk-fbsvc-68774d454c.json")
firebase_admin.initialize_app(cred)
db_firestore = firestore.client()

def parse_message(message):
    """Parse différents formats de message et retourne TOUJOURS un dictionnaire"""
    try:
        print(f"🔄 Tentative de parsing du message: {message}")
        
        # Essayer d'abord le JSON standard
        return json.loads(message)
    except json.JSONDecodeError:
        try:
            # Essayer avec ast.literal_eval pour le format Python
            parsed = ast.literal_eval(message)
            if isinstance(parsed, dict):
                return parsed
            else:
                return {"value": parsed}
        except (ValueError, SyntaxError):
            try:
                # Essayer de nettoyer et reparser
                cleaned = message.strip().replace("'", '"')
                # Ajouter les guillemets manquants autour des clés
                cleaned = cleaned.replace('{', '{"').replace(':', '":').replace(',', ',"')
                return json.loads(cleaned)
            except:
                # Si tout échoue, créer un dictionnaire avec le message brut
                print(f"⚠ Format non reconnu, création d'un dictionnaire avec le message brut")
                return {"raw_data": message, "original_message": message}

def persistData(message):
    try:
        print(f"🔧 Message reçu: {message}")
        print(f"🔧 Type du message: {type(message)}")
        
        # Parser le message - cette fonction doit TOUJOURS retourner un dict
        json_object = parse_message(message)
        
        # Vérifier que nous avons bien un dictionnaire
        if not isinstance(json_object, dict):
            print(f"❌ Le parsing n'a pas retourné un dictionnaire: {type(json_object)}")
            json_object = {"raw_data": str(json_object)}
        
        # Ajouter le timestamp
        json_object['time'] = str(datetime.now())
        json_object['received_at'] = datetime.now().isoformat()
        
        print(f"📊 Objet parsé: {json_object}")
        print(f"📊 Type de l'objet parsé: {type(json_object)}")
        
        # 1. Firebase Realtime Database
        print("💾 Sauvegarde dans Realtime Database...")
        realtime_result = database.child('temperature').push(json_object)
        print(f"✅ Realtime DB: {realtime_result}")
        
        # 2. Firebase Firestore
        print("💾 Sauvegarde dans Firestore...")
        doc_ref = db_firestore.collection("temperature").document()
        doc_ref.set(json_object)
        print(f"✅ Firestore: Document créé avec ID: {doc_ref.id}")
        
        print("🎉 Données sauvegardées avec succès!")
        return True
        
    except Exception as e:
        print(f"❌ Erreur dans persistData: {e}")
        import traceback
        traceback.print_exc()
        return False