#!/usr/bin/python3
from fastapi import FastAPI
import random
app = FastAPI()

@app.get("/")
def read_root():
    return {"status":"ok"}

@app.get("/random")
def get_random():
    return {"random_number": random.randint(1,50)}