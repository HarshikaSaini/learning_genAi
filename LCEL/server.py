from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langserve import add_routes
import os
from dotenv import load_dotenv
load_dotenv()

## setup the model
groq_api_key = os.getenv("GROQ_API_KEY")
model = ChatGroq(model="groq/compound",groq_api_key=groq_api_key)

## setup the prompt
systemTemplate = "Translae the following into {language} :"
prompt_template = ChatPromptTemplate.from_messages([
    ("system",systemTemplate),
    ("human",'{text}')
])

## setup the output parser
output_parser = StrOutputParser()

## chain everything together
chain = prompt_template | model | output_parser

## setup the server
app = FastAPI(
    title="LCEL Server",
    description="A server for the LCEL chain",
    version="0.1.0"
)

## add routes(comming from langserve)  to the chain 
add_routes(app,chain,path="/translate")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app,host="127.0.0.1",port=8000)

