import os

import psycopg
from fastapi import FastAPI,HTTPException

app = FastAPI()

@app.get("/api/greeting")
def get_greeting():
    with psycopg.connect(
        host="127.0.0.1",
        dbname="welcome_db",
        user="welcome_app",
        password=os.environ["WELCOME_DB_PASSWORD"],
    )  as connection:
        row = connection.execute(
            "SELECT message FROM greetings WHERE id = 1"
        ).fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail = "Greeting not found")

    return {"message": row[0]}


