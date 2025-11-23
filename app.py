import streamlit as st
import pandas as pd
import plotly.express as px
import os

# --- Imports da IA (Direto, sem try/except) ---
# Se falhar aqui, você verá o erro exato no terminal
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser

# --- Configuração da Página ---
st.set_page_config(
    page_title="Dashboard PDV Móvel 4.0",
    page_icon="📊",
    layout="wide"
)

# --- Função para Carregar os Dados ---
@st.cache_data
def carregar_dados(caminho_arquivo):
    if not os.path.exists(caminho_arquivo):
        return None
    
    try:
        df = pd.read_csv(caminho_arquivo)
    except UnicodeDecodeError:
        df = pd.read_csv(caminho_arquivo, encoding='utf-8-sig')
        
    df['Data_Hora'] = pd.to_datetime(df['Data_Hora'])
    return df

# --- Função de Relatório com IA (Groq) ---
def resumo_estatistico(pergunta: str, df: pd.DataFrame, api_key: str) -> str:
    """Gera um resumo estatístico usando a Groq com base no DataFrame filtrado."""
    
    if not api_key:
        return "⚠️ Por favor, insira sua API Key da Groq na barra lateral."

    # Inicializa a LLM apontando para a Groq
    # Llama 3.1 8b é rápido e eficiente
    try:
        llm = ChatGroq(
            model="llama-3.1-8b-instant",
            api_key=api_key,
            temperature=0.5
        )
    except Exception as e:
        return f"Erro ao configurar a IA (Groq): {e}"

    # Prepara os dados (Estatísticas Descritivas)
    estatisticas_descritivas = df.describe(include='number').transpose().to_string()

    # Template de Prompt
    template_texto = """Você é um analista de dados encarregado de interpretar resultados estatísticos de uma base de dados
a partir de uma {pergunta} feita pelo usuário.

A seguir, você encontrará as estatísticas descritivas da base de dados:
============ESTATÍSTICAS DESCRITIVAS============
{resumo}
================================================

Com base nesses dados, elabore um resumo explicativo com linguagem clara, acessível e fluída, destacando
os principais pontos dos resultados. Inclua:
1. Um título: ## Relatório de estatísticas descritivas;
2. Uma visão geral das estatísticas das colunas numéricas;
3. Um parágrafo sobre cada uma das colunas, comentando informações sobre seus valores;
4. Identificação de possíveis outliers com base nos valores mínimo e máximo;
5. Recomendações de próximos passos na análise com base nos padrões identificados.
"""
    
    prompt = PromptTemplate(
        template=template_texto,
        input_variables=['pergunta', 'resumo']
    )

    # Cria a cadeia (Chain)
    cadeia = prompt | llm | StrOutputParser()
    
    # Invoca a cadeia
    try:
        resposta = cadeia.invoke({"pergunta": pergunta, "resumo": estatisticas_descritivas})
        return resposta
    except Exception as e:
        return f"Ocorreu um erro ao gerar o relatório com a Groq: {e}"


# ==============================================================
# INÍCIO DO APP
# ==============================================================

# Carregar Dados
arquivo_dados = 'pdv_vendas.csv'
df_vendas = carregar_dados(arquivo_dados)

if df_vendas is not None:
    
    # --- Barra Lateral ---
    st.sidebar.title("⚙️ Configurações")
    
    # Seção de IA na Sidebar
    st.sidebar.markdown("### 🧠 Configuração IA (Groq)")
    st.sidebar.markdown("Obtenha sua chave em [console.groq.com](https://console.groq.com/keys)")
    groq_api_key = st.sidebar.text_input("Groq API Key", type="password", help="Insira sua chave da API da Groq.")
    
    st.sidebar.markdown("---")
    st.sidebar.header("Filtros de Dados")

    # Filtros
    categorias = st.sidebar.multiselect(
        "Categorias:",
        options=df_vendas['Categoria_Produto'].unique(),
        default=df_vendas['Categoria_Produto'].unique()
    )
    
    metodos = st.sidebar.multiselect(
        "Métodos de Pagamento:",
        options=df_vendas['Metodo_Pagamento'].unique(),
        default=df_vendas['Metodo_Pagamento'].unique()
    )
    
    data_min = df_vendas['Data_Hora'].min().date()
    data_max = df_vendas['Data_Hora'].max().date()
    datas_selecionadas = st.sidebar.date_input(
        "Período:",
        value=(data_min, data_max),
        min_value=data_min,
        max_value=data_max
    )

    # Aplicação dos Filtros
    if len(datas_selecionadas) == 2:
        inicio_datetime = pd.to_datetime(datas_selecionadas[0])
        fim_datetime = pd.to_datetime(datas_selecionadas[1]) + pd.Timedelta(days=1)
        
        df_filtrado = df_vendas[
            (df_vendas['Categoria_Produto'].isin(categorias)) &
            (df_vendas['Metodo_Pagamento'].isin(metodos)) &
            (df_vendas['Data_Hora'] >= inicio_datetime) &
            (df_vendas['Data_Hora'] < fim_datetime)
        ]
    else:
        df_filtrado = df_vendas

    # --- Título Principal ---
    st.title("📊 Dashboard PDV Móvel 4.0")
    
    # --- CRIAÇÃO DAS ABAS ---
    aba_dashboard, aba_relatorios = st.tabs(["📈 Visão Geral", "🤖 Relatórios com IA"])

    # ==========================================
    # ABA 1: DASHBOARD (Visual)
    # ==========================================
    with aba_dashboard:
        st.markdown("### Monitoramento em Tempo Real")
        
        # KPIs
        col1, col2, col3 = st.columns(3)
        faturamento = df_filtrado['Preco_Total'].sum()
        vendas = df_filtrado.shape[0]
        ticket = faturamento / vendas if vendas > 0 else 0
        
        col1.metric("Faturamento", f"R$ {faturamento:,.2f}", border=True)
        col2.metric("Vendas", f"{vendas}", border=True)
        col3.metric("Ticket Médio", f"R$ {ticket:,.2f}", border=True)
        
        st.divider()
        
        # Gráficos
        col_g1, col_g2 = st.columns(2)
        
        with col_g1:
            fig_cat = px.pie(df_filtrado, names='Categoria_Produto', values='Preco_Total', title='Faturamento por Categoria')
            st.plotly_chart(fig_cat, use_container_width=True)
            
        with col_g2:
            df_pag = df_filtrado.groupby('Metodo_Pagamento')['Preco_Total'].sum().reset_index()
            fig_pag = px.bar(df_pag, x='Metodo_Pagamento', y='Preco_Total', title='Faturamento por Pagamento', text_auto='.2s')
            st.plotly_chart(fig_pag, use_container_width=True)
            
        # Gráfico Temporal
        df_temp = df_filtrado.set_index('Data_Hora').resample('D')['Preco_Total'].sum().reset_index()
        fig_line = px.line(df_temp, x='Data_Hora', y='Preco_Total', title='Evolução Diária', markers=True)
        st.plotly_chart(fig_line, use_container_width=True)

    # ==========================================
    # ABA 2: RELATÓRIOS COM IA
    # ==========================================
    with aba_relatorios:
        st.header("🤖 Analista Virtual de Dados (Groq)")
        
        # REMOVIDA A VERIFICAÇÃO if not HAS_LANGCHAIN
        # O código assume que as bibliotecas estão lá.
        
        st.markdown("""
        Esta ferramenta utiliza a **Groq** (com modelo Llama 3) para analisar os dados **filtrados atualmente**.
        """)
        
        col_input, col_btn = st.columns([4, 1])
        
        with col_input:
            pergunta_usuario = st.text_input(
                "O que você deseja saber sobre os dados?", 
                value="Faça uma análise descritiva sobre o desempenho de vendas neste período."
            )
        
        with col_btn:
            st.write("") # Espaçamento
            st.write("") 
            btn_gerar = st.button("Gerar Relatório ✨", type="primary")
        
        if btn_gerar:
            if not groq_api_key:
                st.warning("⚠️ Você precisa inserir sua API Key da Groq na barra lateral primeiro.")
            else:
                with st.spinner("A Groq está analisando os dados..."):
                    resultado = resumo_estatistico(pergunta_usuario, df_filtrado, groq_api_key)
                    
                    st.markdown("---")
                    st.markdown(resultado)
                    st.success("Análise concluída!")

else:
    st.error(f"O arquivo '{arquivo_dados}' não foi encontrado. Por favor, gere os dados primeiro.")
    st.button("Gerar Dados de Exemplo", on_click=lambda: st.warning("Execute o script de geração de dados separado primeiro."))