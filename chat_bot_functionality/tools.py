from functools import partial

from langchain_core.tools import Tool
from langchain_tavily import TavilySearch

from customer_support_agent.chat_bot_functionality.rag import get_retriver_chain

def retrive_customer_support_data(input:str,chat_history):
    '''

    :param input:Query From Customer
    :param chat_history: previous chat history
    :return: data retrived from vector database
    '''
    chain = get_retriver_chain()
    chat_history = []
    res = chain.invoke({"input": "Tell me about Initial charge of SmartWatch Pro X1",
                        "chat_history": chat_history})
    answer = res['answer']
    chat_history.append(answer)
    return (answer,chat_history)

def fetch_tools(chat_history):
    tools = [
        Tool(
            name="Customer Support Data Retriver",
            func=partial(retrive_customer_support_data, chat_history=chat_history),
            description="Fetches answer for product or any customer support query from vector db and returns"
        ),
        TavilySearch()
    ]
    return tools