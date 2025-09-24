import os
from decouple import config
import streamlit as st

from langchain import hub
from langchain.agents import create_react_agent, AgentExecutor
from langchain.prompts import PromptTemplate
from langchain_community.utilities.sql_database import SQLDatabase
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.chat_models import ChatOpenAI


os.environ['GOOGLE_API_KEY'] = config('GEMINI_API_KEY')

st.set_page_config(page_title='Estoque IA', page_icon='📦')
st.header('Assistente de Estoque com IA')

model_options = ['gemini', 'qwen']
select_model = st.sidebar.selectbox('Selecione o modelo de IA', model_options)

llm = None

if select_model == 'gemini':
    llm = ChatGoogleGenerativeAI(model='gemini-2.5-flash', temperature=1)

elif select_model == 'qwen':
    llm = ChatOpenAI(
        model='qwen/qwen3-1.7b',
        temperature=0.7,
        openai_api_key=config('OPENAI_API_KEY'),
        openai_api_base=config('OPENAI_API_BASE'),
    )

st.sidebar.markdown('### Sobre')
st.sidebar.markdown('Este aplicativo utiliza modelos de IA para auxiliar na gestão de estoque.')

st.write('Faça perguntas sobre o estoque de produtos, preços e reposições.')
user_question = st.text_input('O que deseja saber sobre o estoque?')

db = SQLDatabase.from_uri("sqlite:///estoque.db")
toolkit = SQLDatabaseToolkit(db=db, llm=llm)

system_message = hub.pull('hwchase17/react')

agent = create_react_agent(
    llm=llm,
    tools=toolkit.get_tools(),
    prompt=system_message,
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=toolkit.get_tools(),
    verbose=True,
    handle_parsing_errors=True,
)

prompt = '''
Responda de forma concisa e direta, use somente a quantidade de token necessário.
Use as ferramentas necessárias para responder perguntas relacionadas ao
estoque de produtos. Você fornecerá insights sobre produtos, preços,
reposição de estoque e relatórios conforme solicitado pelo usuário.
A resposta final deve ter uma formatação amigável de visualização para o usuário.
Sempre responda em português brasileiro.
Pergunta: {q}
'''
prompt_template = PromptTemplate.from_template(prompt)

if st.button('Consultar'):
    if user_question:
        with st.spinner('Processando sua consulta...'):
            try:
                formatted_prompt = prompt_template.format(q=user_question)
                output = agent_executor.invoke({'input': formatted_prompt})
                st.markdown(output.get('output'))
            except Exception as e:
                st.error(f"Ocorreu um erro: {e}")
    else:
        st.warning('Por favor, insira uma pergunta sobre o estoque.')
