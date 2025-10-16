from itertools import chain
from dotenv import load_dotenv

load_dotenv()

from langchain import hub
from langchain.agents import AgentExecutor
from langchain.agents.react.agent import create_react_agent
from langchain_tavily import TavilySearch
from langchain_openai import ChatOpenAI

tools = [TavilySearch()]
llm = ChatOpenAI(model="gpt-4o")

react_prompt = hub.pull("hwchase17/react")
agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=react_prompt,
)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, handle_parsing_errors=True)

chain = agent_executor

def main():
    result = chain.invoke(
        input={
            "input": "search for the 3 job posting for an AI engineer using langchain in the bay area on linkedin"
        }
    )
    print(result)


if __name__ == "__main__":
    main()
