# uvicorn main:app --reload
# pip3 install -- upgrade uvicorn websockets
from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi import Form
from dotenv import load_dotenv
import os
import time
from datetime import datetime
from pathlib import Path
import requests

load_dotenv()
CHEIE_OPEN_WEATHER = os.getenv("OPEN_WEATHER_API_KEY")
numele_tau = os.getenv("NUME")
app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/style.css")
def stylesheet():
    return FileResponse(
        Path(__file__).parent / "templates" / "style.css",
        media_type="text/css",
    )

def salut(ora_curenta):
    ora_curenta = ora_curenta.strftime("%H")
    ora_curenta = int(ora_curenta)
    if ora_curenta < 12:
        return "Buna dimineata"
    else:
        if ora_curenta < 18:
            return "Buna ziua"
    return "Buna seara"

def showDate(data_curenta):
    ziua_curenta = data_curenta.strftime("%A")
    match ziua_curenta:
        case "Monday":
            ziua_curenta = "Luni"
        case "Tuesday":
            ziua_curenta = "Marti"
        case "Wednesday":
            ziua_curenta = "Miercuri"
        case "Thursday":
            ziua_curenta = "Joi"
        case "Friday":
            ziua_curenta = "Vineri"
        case "Saturday":
            ziua_curenta = "Sambata"
        case "Sunday":
            ziua_curenta = "Duminica"
        case _:
            ziua_curenta = "Alta zi"
    
    luna_curenta = data_curenta.strftime("%B")
    match luna_curenta:
        case "January":
            luna_curenta = "ianuarie"
        case "February":
            luna_curenta = "februarie"
        case "March":
            luna_curenta = "martie"
        case "April":
            luna_curenta = "aprilie"
        case "May":
            luna_curenta = "mai"
        case "June":
            luna_curenta = "iunie"
        case "July":
            luna_curenta = "iulie"
        case "August":
            luna_curenta = "august"
        case "September":
            luna_curenta = "septembrie"
        case "October":
            luna_curenta = "octombrie"
        case "November":
            luna_curenta = "noiembrie"
        case "December":
            luna_curenta = "decembrie"
        case _:
            luna_curenta = "Alta luna"
    anul_curent = data_curenta.strftime("%Y")

    return f"{ziua_curenta}, {data_curenta.strftime('%d')} {luna_curenta} {anul_curent}"

@app.get("/")
def radacina():
    """Ruta / ne trimite direct la /home."""
    return RedirectResponse("/home")


@app.get("/home")
def home(request: Request):
    acum = datetime.now()
    return templates.TemplateResponse(
        request,
        "index.html",
        {"ora": acum.strftime("%H:%M"), 
         "salut": salut(acum), 
         "data_curenta": showDate(acum)},
    )
