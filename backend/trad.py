from google import genai
from dotenv import load_dotenv
import os
from fpdf import FPDF
import pymupdf


load_dotenv("chave.env")
chave = os.getenv("CHAVE_GEMINI")
cliente = genai.Client(api_key=chave)

def traduzir(idioma_origem: str, idioma_destino: str):
    
    arq_txt = cliente.files.upload(file='texto.txt')

    response = cliente.models.generate_content(
        
        model="gemini-3.8-flash",
        contents= [f'Traduza integralmente o conteúdo deste arquivo do {idioma_origem} para {idioma_destino}. Preserve o significado original, o contexto e a organização do texto. Não adicione introduções, comentários, explicações, opiniões ou conclusões. Não resuma nem omita trechos. Retorne exclusivamente o texto traduzido.', arq_txt]
        
    )
    
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)
    pdf.multi_cell(0, 10, text=response.text)

    pdf.output("traduzido.pdf")
 