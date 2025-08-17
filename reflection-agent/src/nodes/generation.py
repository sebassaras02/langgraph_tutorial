from typing import Sequence

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import BaseMessage
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv

load_dotenv('../../../.env')

generation_prompt = ChatPromptTemplate(
    [
        (
            'system', 'You are a tech LinkedIn influencer. Generate the best possible post to get the most engagement. Generate the post based on the user request or thoughts. If the user provides a critique, always improve based on this critique.'   
        ),
        MessagesPlaceholder(variable_name="messages")
    ]
)

llm = ChatOpenAI()
generation_chain = generation_prompt | llm


def generation_node(state: Sequence[BaseMessage]):
    """ 
    This node generates the content based on the provided input.
    """
    return generation_chain.invoke({"messages": state})