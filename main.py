from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

class GPSData(BaseModel):
    latitude: float
    longitude: float
    speed: float
    shock: bool

latest_data = {}

@app.post("/api/iot/upload")
def upload_gps(data: GPSData):
    global latest_data
    latest_data = {
        "latitude": data.latitude,
        "longitude": data.longitude,
        "speed": data.speed,
        "shock": data.shock,
        "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return {"status": "success", "data": latest_data}

@app.get("/api/iot/live")
def get_live():
    return latest_data
