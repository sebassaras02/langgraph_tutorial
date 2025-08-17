from langgraph.graph import MessageGraph

from nodes.generation import generation_node
from nodes.reflection import reflection_node

from edges.operations import should_continue

import settings


# DEFINE THE GRAPH
builder = MessageGraph()
# add the nodes
builder.add_node(GENERATE, generation_node)
builder.add_node(REFLECT, reflection_node)

# set the entry point
builder.set_entry_point(GENERATE)

# define the conditional edge
builder.add_conditional_edges(GENERATE, should_continue)

# add the node in the REFLECT state
builder.add_edge(REFLECT, GENERATE)

# compile the graph
graph = builder.compile()

# show the graph
graph.get_graph().print_ascii()