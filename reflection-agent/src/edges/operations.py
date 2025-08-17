from typing import List

from langchain_core.messages import BaseMessage
from langgraph.graph import END

import settings 

def should_continue(state: List[BaseMessage]):
    """ 
    This function determine whether to continue a process or not 
    based on the number of interactions
    """
    if len(state) > 3:
        return END
    else:
        return REFLECT