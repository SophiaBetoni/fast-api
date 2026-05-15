from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello_world():
    return {"mensagem": "Hello, World com FastAPI!", "status": "sucesso"}