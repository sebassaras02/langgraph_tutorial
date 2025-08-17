from typing import List, Sequence

from langchain_core.messages import BaseMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv

load_dotenv('../../../.env')


reflection_prompt = ChatPromptTemplate(
    [
        (
            'system', 'You are a viral LinkedIn influencer, you are grading a post. Always provide detailed recommendations to help the author improve their post.'
        ),
        MessagesPlaceholder(variable_name="messages")
    ]
)

llm = ChatOpenAI()
reflection_chain = reflection_prompt | llm

def reflection_node(state: Sequence[BaseMessage]) -> List[BaseMessage]:
    """ 
    This node is responsible for reflecting on the generated content.
    """
    answer = reflection_chain.invoke({"messages": state})
    return [HumanMessage(content=answer.content)]