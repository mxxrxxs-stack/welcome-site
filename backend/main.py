from fastapi import FastAPI

app = FastAPI()

@app.get("/api/greeting")
def get_greeting():
	return {"message": "Welcome"}

