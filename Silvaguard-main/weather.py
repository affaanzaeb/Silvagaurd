# weather.py
import random
import numpy as np

def generate_wind():
    return np.array([random.uniform(-1,1),random.uniform(-1,1)])

def rain_event(forest):
    for row in forest:
        for cell in row:
            cell.temperature -= 2
            cell.humidity += 5