from typing import List

from langchain.agents import create_react_agent, AgentExecutor
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import RunnableLambda

from customer_support_agent.chat_bot_functionality.output_format import ResponseOfAgent
from customer_support_agent.chat_bot_functionality.tools import fetch_tools
from customer_support_agent.util.util import llm
from customer_support_agent.chat_bot_functionality.prompts import advanced_chat_prompt

def run_agent_langchain(input, chat_history):
    tools=fetch_tools(chat_history)
    output_parser=PydanticOutputParser(pydantic_object=ResponseOfAgent)
    llm_used=llm
    prompt=(
        advanced_chat_prompt.partial(
            format_instructions=output_parser.get_format_instructions()
        )
    )
    agent=create_react_agent(
        llm=llm,
        tools=tools,
        prompt=prompt
    )
    agent_executor=AgentExecutor(agent=agent,tools=tools,verbose=True,handle_parsing_errors=True)
    extract_output=RunnableLambda(lambda x:x["output"])
    parse_output=RunnableLambda(lambda x:output_parser.parse(x))
    chain=agent_executor|extract_output|parse_output
    output=chain.invoke({"input":input,"chat_history":chat_history})
    return output

def take_query(input:str,chat_history=None):
    if chat_history is None:
        chat_history=[]

    answer = run_agent_langchain(input, chat_history)
    updated_history={"input":input,"output":answer.output}
    return {"answer":answer.output,"chat_history":updated_history}


if __name__=="__main__":
    print("Hello React Agent")
    chat_history=None
    input="Tell me about Initial charge of SmartWatch Pro X1 from customer support data"
    answer=take_query(input, chat_history)
    print(answer["answer"])
    chat_history=answer["chat_history"]
    input="Tell me about Key features os that watch"
    answer = take_query(input, chat_history)
    print(answer["answer"])
    chat_history = answer["chat_history"]
    input="What is the weather in LA"
    answer = take_query(input, chat_history)
    print(answer["answer"])
    chat_history = answer["chat_history"]
    input="Tell me abot the battery"
    answer = take_query(input, chat_history)
    print(answer["answer"])
    chat_history = answer["chat_history"]
    print(chat_history)


