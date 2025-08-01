from fastapi import FastAPI
from fastapi.responses import JSONResponse
import csv

app = FastAPI()

@app.get("/data")
def get_data():
    try:
        with open("data.csv", mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            data = list(reader)
        return JSONResponse(content=data)
    except FileNotFoundError:
        return JSONResponse(status_code=404, content={"error": "CSV file not found"})
