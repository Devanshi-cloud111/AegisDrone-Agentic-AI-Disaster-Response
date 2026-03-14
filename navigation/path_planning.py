import random

def next_search_location():

    x = random.randint(0,100)
    y = random.randint(0,100)

    return f"Moving drone to coordinates ({x},{y})"