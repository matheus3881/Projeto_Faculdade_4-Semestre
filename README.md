# 📱 PDV Móvel 4.0 - Dashboard & Monitoramento Inteligente
Bem-vindo ao repositório do PDV Móvel 4.0. Esta aplicação é uma plataforma web interativa 
desenvolvida para monitorar dados de vendas simulados de um Ponto de Vendas 
Móvel e auxiliar na gestão do projeto utilizando Inteligência Artificial.

O projeto integra visualização de dados em tempo real com capacidades de IA Generativa 
para criar relatórios de status e compilar lições aprendidas automaticamente.

## 🚀 Funcionalidades Principais
📊 1. Dashboard de Monitoramento (Módulo Visual)
-  KPIs em Tempo Real: Faturamento total, volume de vendas e ticket médio.
-  Filtros Dinâmicos: Filtragem por categoria de produto, método de pagamento e período customizado.
-  Gráficos Interativos (Plotly):
    - Distribuição de vendas por categoria (Pizza).
    - Faturamento por método de pagamento (Barras).
    - Evolução do faturamento ao longo do tempo (Linha).
  
🤖 2. Assistente de Gestão com IA (Groq/Llama 3)Utiliza a API da Groq (modelo Llama 3) para automatizar tarefas de gestão:
- Gerador de Relatórios de Status: Cria e-mails formais e resumos executivos semanais combinando dados qualitativos (atividades da equipe) com dados quantitativos (vendas).
- Compilador de Lições Aprendidas: Analisa feedbacks e anotações soltas para estruturar um documento de encerramento de ciclo (Keep/Change/Action).

## 🛠️ Tecnologias UtilizadasLinguagem: 
- Python 3.8+
- Frontend/Framework: Streamlit
- Manipulação de Dados: Pandas
- Visualização: Plotly Express
- Inteligência Artificial:
    - Groq Cloud (Inferência rápida de LLMs)
    - LangChain (Orquestração de prompts)
    - Modelo: llama-3.1-8b-instant

## 📂 Estrutura do Projeto
```
📁 pdv-movel/
│
├── app.py                # Código principal da aplicação Streamlit
├── gerar_dados.py        # Script para criar a base simulada (pdv_vendas.csv)
├── pdv_vendas.csv        # Base de dados (gerada automaticamente)
├── requirements.txt      # Lista de dependências do projeto
└── README.md             # Documentação do projeto
```
## ⚙️ Instalação e Configuração
Siga os passos abaixo para rodar o projeto localmente:
### 1. Pré-requisitosCertifique-se de ter o Python instalado. É recomendável criar um ambiente virtual:
```
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```
### 2. Instalar DependênciasInstale as bibliotecas necessárias executando o comando abaixo: 
`pip install streamlit pandas plotly langchain-groq langchain`

### 3. Gerar os Dados (Simulação)Antes de abrir o dashboard, você precisa criar a base de dados fictícia. Execute o script de geração (se você ainda não tiver o arquivo pdv_vendas.csv):
`python gerar_dados.py`

### 4. Obter Chave da API (Groq)
Para usar as funcionalidades de IA, você precisará de uma chave gratuita da Groq:
  1. Acesse console.groq.com/keys.
  2. Crie uma nova API Key.
  3. Copie a chave (você irá inseri-la na barra lateral da aplicação).


## ▶️ Como Executar
Com tudo instalado, execute o comando do Streamlit:
`streamlit run app.py`
O navegador abrirá automaticamente no endereço http://localhost:8501.

## 📖 Como Usar a IA no Dashboard
  1. No menu lateral esquerdo, cole sua Groq API Key no campo "Configuração IA".
  2. Vá até a aba "🤖 Relatórios com IA".
  3. Escolha uma das sub-abas:
       - Relatório de Status: Preencha o que a equipe fez na semana (Atividades, Próximos Passos, Riscos) e clique em "Gerar". A IA lerá seus textos e cruzar com os números de vendas para criar o relatório.
       - Lições Aprendidas: Cole anotações gerais sobre o projeto e a IA estruturará os pontos positivos (Keep), o que melhorar (Change) e ações futuras.


## 📝 LicençaEste projeto foi desenvolvido para fins educacionais como parte do Projeto Final do curso de Tecnologia.
