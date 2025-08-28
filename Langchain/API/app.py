# from langchain_core.prompts import ChatPromptTemplate
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.chains import LLMChain
from langchain_groq import ChatGroq
from langchain_community.llms import Ollama
from fastapi import FastAPI
from langserve import add_routes
import uvicorn 
from langchain_core.prompts import ChatPromptTemplate


# import streamlit as st
import os
from dotenv import load_dotenv
load_dotenv() 
os.environ['GROQ_API_KEY'] = os.getenv('GROQ_API_KEY')

app = FastAPI(
    title = 'Langchain server',
    version = '1.0',
    decscription = 'A simple API server'
)

model = ChatGroq(model_name="llama3-8b-8192", temperature=0) # Adjust temperature as needed

#another model
llm = Ollama(model= 'llama2')

prompt1 = ChatPromptTemplate.from_template("write an essay on {topic} in 100 words")
prompt2 = ChatPromptTemplate.from_template("write an poem on {topic} in 100 words")

add_routes(
    app,
    prompt1|model,
    path = "/essay"
)

add_routes(
    app,
    prompt2|llm,
    path = "/poem"
)


if __name__ =="__main__":
    uvicorn.run(app,host= 'localhost', port = 8000)


