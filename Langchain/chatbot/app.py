from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.chains import LLMChain
from langchain_groq import ChatGroq

import streamlit as st
import os
from dotenv import load_dotenv
load_dotenv() 
os.environ['GROQ_API_KEY'] = os.getenv('GROQ_API_KEY')
os.environ['LANGCHAIN_TRACING_V2'] = 'true'
os.environ['LANGCHAIN_API_KEY'] = os.getenv('LANGCHAIN_API_KEY')
#prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful AI assistant. Please response to user the queries"),
    ("user", "Question: {question}")
])

llm = ChatGroq(model_name="llama3-8b-8192", temperature=0) # Adjust temperature as needed
st.title('Langchain demo with Groq')
input_text = st.text_input('ask your question here')

output_parser = StrOutputParser()
chain = LLMChain(llm=llm, prompt=prompt, output_parser=output_parser)

if input_text:
    response = chain.run({"question": input_text})
    st.write(response)
