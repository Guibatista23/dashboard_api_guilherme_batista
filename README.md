# 📊 Dashboard de Gastos Inteligente com Integração API

Este projeto consiste em um ecossistema de análise de dados que integra uma API em Python (FastAPI) com um Dashboard interativo no Power BI.

## 🚀 Tecnologias Utilizadas
* Python / FastAPI: Para a criação da API que fornece os dados.
* Uvicorn: Servidor ASGI para rodar a aplicação.
* Power BI: Para visualização de dados e lógica DAX avançada.
* DAX: Utilizado para formatação condicional reativa e medidas inteligentes.

## 💡 Funcionalidades
- Integração Real-time: O Power BI consome dados diretamente do endpoint local da API.
- Alertas Visuais: Cores das barras mudam automaticamente (Verde/Vermelho) baseadas no valor do gasto através de medidas DAX.
- Navegação Dinâmica: Filtros por lugar e categoria com dicas de ferramentas (Tooltips) personalizadas.

## 🔧 Como rodar o projeto
1. Instale as dependências: pip install fastapi uvicorn
2. Inicie a API: uvicorn api:app --reload
3. Abra o arquivo .pbix e clique em Atualizar para carregar os dados.
