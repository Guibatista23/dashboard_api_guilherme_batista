import pandas as pd
import sqlite3
from fastapi import FastAPI


dados = [
    ['Crédito', 10.30, 'PostoToquio', '04:57'],
    ['Crédito', 15.45, 'PostoToquio', '04:27'],
    ['Crédito', 8.00, 'PostoToquio', '03:57'],
    ['Crédito', 10.30, 'PostoToquio', '03:56'],
    ['Crédito', 36.00, 'Bar Farroupilha Maringa', '02:37'],
    ['Crédito', 16.00, 'Mp* Espetinhodoce', '22:25'],
    ['Crédito', 9.50, 'Mp*Espetinhodoce', '22:22'],
    ['Crédito', 15.00, 'Salgados Do val', '13:03'],
    ['Crédito', 3.25, 'Bar Farroupilha', '23:38'],
    ['Crédito', 3.00, 'Mp *cff Maringa Bra', '23:31'],
    ['Crédito', 18.00, 'Edilson Rodrigues', '22:25'],
    ['Crédito', 15.00, 'Mp* cff', '00:06'],
    ['Crédito', 10.00, '59451338felipe', '23:00'],
    ['Crédito', 20.00, 'PostoToquio', '22:31'],
    ['Crédito', 25.00, 'Texas burguer', '21:56']
]


df = pd.DataFrame(dados, columns=['Tipo', 'Valor', 'Lugar', 'Horario'])
df['Lugar'] = df['Lugar'].str.replace(' Maringa', '').str.replace(' Bra', '').str.replace('Mp* ', '').str.replace('Mp*', '')


def inteligencia_financeira(lugar):
    lugar = lugar.lower()
    if 'posto' in lugar or 'toquio' in lugar:
        return 'Transporte', 'Essencial'
    elif 'burguer' in lugar or 'espetinho' in lugar or 'salgados' in lugar:
        return 'Alimentação', 'Lazer/Variável'
    elif 'bar' in lugar or 'farroupilha' in lugar:
        return 'Lazer Noturno', 'Não Essencial'
    elif 'felipe' in lugar or 'edilson' in lugar:
        return 'Serviços/Transferências', 'A analisar'
    else:
        return 'Outros', 'Indefinido'


df[['Categoria', 'Prioridade']] = df['Lugar'].apply(lambda x: pd.Series(inteligencia_financeira(x)))


conexao = sqlite3.connect('meus_gastos.db')
df.to_sql('gastos', conexao, if_exists='replace', index=False)
conexao.close()
print("✅ Banco de dados 'meus_gastos.db' atualizado com Sucesso!")


app = FastAPI()

@app.get("/")
def home():
    return {"status": "API Online", "projeto": "Dashboard Guilherme"}

@app.get("/gastos")
def pegar_gastos():
    conn = sqlite3.connect('meus_gastos.db')
    df_api = pd.read_sql("SELECT * FROM gastos", conn)
    conn.close()
    return df_api.to_dict(orient='records')