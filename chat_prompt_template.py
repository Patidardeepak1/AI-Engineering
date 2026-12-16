import dotenv
import os
import string
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.agents import create_agent
from langchain_core.prompts import PromptTemplate,ChatPromptTemplate




dotenv.load_dotenv()





class Agent:
    def __init__(self):
        self.llm=ChatGroq(
            model='openai/gpt-oss-20b',
            temperature=0.5,
        )
        

      

    def chat_loop(self):
       prompt=ChatPromptTemplate.from_messages([
            ('system','you are translator from {origin} to {to} '),
            ('human','{input}') 
       ])

       chain=prompt | self.llm

       response=chain.invoke({'origin':'english','to':'hindi','input':'hello how are you'})

       print(response.content)

    #messages=prompt.format_messages(origin='english',to='french',input='hello how are you')
       

    #print(messages)
     






def main():
    # reponse=llm.invoke("what is cpaital of india")
    # print(reponse.tool_calls)

    agent=Agent()
    agent.chat_loop()


if __name__ == "__main__":
    main()
