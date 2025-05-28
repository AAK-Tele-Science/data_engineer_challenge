from fastapi import FastAPI, HTTPException
from typing import List, Dict
import requests

app = FastAPI(title="World Bank Country API")

COUNTRIES_DATA: List[Dict] = []

@app.on_event("startup")
def load_data():
    global COUNTRIES_DATA
    url = "https://api.worldbank.org/v2/country?format=json&per_page=300"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        COUNTRIES_DATA = data[1]
    else:
        COUNTRIES_DATA = []

@app.get("/countries", response_model=List[Dict])
def list_countries():
    return COUNTRIES_DATA

@app.get("/country/{country_code}", response_model=Dict)
def get_country_data(country_code: str):
    for country in COUNTRIES_DATA:
        if country['id'].lower() == country_code.lower():
            return country
    raise HTTPException(status_code=404, detail="Country not found")
### if you want to run the app: go to directory and run 'uvicorn main:app --reload' in bash
###then: write this in your browser 'http://127.0.0.1:8000/docs' 
### now you can see this FastAPI App !!!
