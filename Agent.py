import dotenv
import os
import string
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.agents import create_agent
from langchain_tavily import TavilySearch


dotenv.load_dotenv()


def get_weather(city:string)->dict:
   
    '''get current weather of city
    Args:
        city: str: name of city'''
    print('called')
    return {
        'city':city,'weather':'sunny temperature:30'}

serch_tool=TavilySearch(max_results=1)



class Agent:
    def __init__(self):
        self.llm=ChatGroq(
            model='openai/gpt-oss-20b',
            temperature=0.7,
        )
        self.messages=[
            SystemMessage(content=f"give answer in short,use the provided tool if needed"),
        ]

        self.agent=create_agent(
            model=self.llm,
            tools=[get_weather,serch_tool],
        )

    def chat_loop(self):
        while True:
            user_input=input('Ask something: (type q to termiante) ').strip().lower()

            if user_input == 'q':
                print('Good luck')
                break
            self.messages.append(HumanMessage(content=user_input))
            # response=self.llm.invoke(self.messages)
            response=self.agent.invoke({"messages":self.messages})
            # self.messages.append(content=response.text)
            self.messages.append(response["messages"][-1])

            # print(response.text)
            print(response["messages"][-1].content)







def main():
    # reponse=llm.invoke("what is cpaital of india")
    # print(reponse.tool_calls)

    agent=Agent()
    agent.chat_loop()


if __name__ == "__main__":
    main()
