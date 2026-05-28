#Importing required modules
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore

#Initializing firebase
cred = credentials.Certificate("./lulu-7cb00-firebase-adminsdk-fbsvc-2c00766a11.json")
firebase_admin.initialize_app(cred)
#Initializing firestore database
db = firestore.client()
