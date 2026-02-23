from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from prompt import TEMPLATE

def create_chain(retriever):
    prompt = ChatPromptTemplate.from_template(TEMPLATE)
    llm = ChatOpenAI(model="gpt-4-turbo", temperature=0)
    chain = prompt | llm | JsonOutputParser()
    return chain, retriever

def query(chain, retriever, scenario, question):
    retrieved_docs = retriever.invoke(question)
    result = chain.invoke({
        "context": retrieved_docs,
        "scenario": scenario,
        "question": question
    })
    return result
