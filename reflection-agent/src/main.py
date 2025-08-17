from graphs.reflect import graph

from langchain_core.messages import HumanMessage

if __name__ == '__main__':
    # Initialize the agent
    print("Initializing the agent...")

    input_message = HumanMessage(content="""In recent months, I've been involved in several clustering projects. During this work, I noticed a gap—no library existed specifically for feature selection or feature ranking in clustering applications. So, I set out to create one, and FeatClus was born!

    🚀 With FeatClus, you can perform feature selection with just a few lines of code, freeing you up to focus on other aspects of your machine learning projects. Learn more about how it works in my article below—I hope you find it useful and enjoyable!

    https://lnkd.in/e4fckvBp 

    If you want to increase the project, feel free to send a PR!

    GitHub repo: https://lnkd.in/eDYszxS8
    Pypi repo: https://lnkd.in/e46RAZZc""")

    response = graph.invoke(input_message)
    print(response)