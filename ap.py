from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def student():
    return {"message": "Hello, World!"}

