from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from pydantic import BaseModel
import pymupdf
from google import genai
from trad import traduzir


class traducao(BaseModel):
    arquivo: UploadFile
    nome: str
    idioma_origem: str
    idioma_destino: str
    

app = FastAPI()

@app.get("/")
def read_root():
    return {"TRADUTOR PDF"}


@app.post("/traduzir/")
def trad(arq: UploadFile, idioma_origem: str, idioma_destino: str): 
    
    nome = arq.filename
    arq_antigo = pymupdf.open(nome)
    saida = open("texto.txt", "wb")
    
    for linha in arq_antigo:
        texto = linha.get_text().encode("utf8")
        saida.write(texto)
        saida.write(bytes((12,)))
    saida.close()
    arq_antigo.close()
    
    
    traduzir(idioma_origem, idioma_destino)
    
    
    return FileResponse (
        path= "C:/Tradutor PDF/traduzido.pdf",
        filename= "traduzido.pdf",
        media_type="application/pdf"
    
    )
    



    
    




