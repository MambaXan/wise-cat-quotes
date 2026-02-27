from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests
import json

app = FastAPI()

# Это нужно, чтобы браузер разрешил фронтенду стучаться на бэкенд
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_FILE = "history.json"

@app.get("/get-quote")
def get_quote():
    # Тянем цитату из внешнего API
    res = requests.get("https://api.adviceslip.com/advice")
    data = res.json()
    advice = data['slip']['advice']
    
    # Сохраняем в историю (наш "база данных" на вечер)
    try:
        with open(DB_FILE, "r") as f:
            history = json.load(f)
    except:
        history = []
        
    history.append(advice)
    
    with open(DB_FILE, "w") as f:
        json.dump(history[-10:], f) # Храним только последние 10
        
    return {"quote": advice}

@app.get("/history")
def get_history():
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except:
        return []