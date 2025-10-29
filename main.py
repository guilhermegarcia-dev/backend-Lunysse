from fastapi import FastAPI, Depends
from dotenv import load_dotenv
import os
from sqlalchemy import text
from sqlalchemy.orm import Session

#importacao da configuracao inicial do banco de dados
from core.database import get_db

# Carrega variaveis de ambiente
load_dotenv()
app = FastAPI(
    tittle=os.getenv("APP_NAME"),
    version=os.getenv("APP_VERSION"),
)
@app.get("/")
def read_root():
    return {"message": "Bem-vindo à API Lunysse!"}

@app.get("/test-db")
def test_datebase_connetion(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"Status": "sucess", "message": "Conexão com o Banco de Dados OK"}
    except Exception as error:
        return{"Status": "error", "message": "Falha na conexão: {error}"}