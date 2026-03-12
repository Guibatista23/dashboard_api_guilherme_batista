from fastapi import FastAPI
import sqlite3
import pandas as pd

app = FastAPI()

def inteligencia_financeira(lugar):
    lugar = str(lugar).lower()
    if 'posto' in lugar or 'toquio' in lugar:
        return 'Transporte', 'Essencial'
    elif 'burguer' in lugar or 'espetinho' in lugar or 'salgados' in lugar or 'texas' in lugar:
        return 'Alimentação', 'Lazer/Variável'
    elif 'bar' in lugar or 'farroupilha' in lugar:
        return 'Lazer Noturno', 'Não Essencial'
    elif 'felipe' in lugar or 'edilson' in lugar:
        return 'Serviços/Transferências', 'A analisar'
    else:
        return 'Outros', 'Indefinido'

def busca_dados_banco():
    conexao = sqlite3.connect('meus_gastos.db')
    df = pd.read_sql("SELECT * FROM gastos", conexao)
    conexao.close()

    # A MÁGICA ACONTECE AQUI: 
    # Mesmo que o banco esteja vazio nessas colunas, o Python preenche agora:
    df[['Categoria', 'Prioridade']] = df['Lugar'].apply(lambda x: pd.Series(inteligencia_financeira(x)))
    
    return df.to_dict(orient='records')

@app.get("/")
def home():
    return {"status": "API de Gastos do Guilherme Online", "processamento": "Ativo"}

@app.get("/gastos")
def pegar_gastos():
    dados = busca_dados_banco()
    return dados