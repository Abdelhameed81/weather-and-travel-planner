from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Weather & Travel Planner"}

@app.get("/weather")
def get_weather():
    return {"message": "This is the weather for Weather & Travel Planner app"}