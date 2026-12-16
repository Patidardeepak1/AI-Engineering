import dotenv
import os
import string
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.agents import create_agent
from langchain_core.prompts import PromptTemplate



dotenv.load_dotenv()





class Agent:
    def __init__(self):
        self.llm=ChatGroq(
            model='openai/gpt-oss-20b',
            temperature=0.5,
        )
        

      

    def chat_loop(self):
        template='''Dear {user_name}
                    I am appolized for the inconvenience caused to you
                    we are now schedule a meeting to resolve your issue.
                    
                    Regards
                    {brand_name}'''

        prompt=PromptTemplate(input_variables=['user_name','brand_name'],template=template)

        result=prompt.format(user_name='John',brand_name='ABC')

        print(result)
        
        





def main():
    # reponse=llm.invoke("what is cpaital of india")
    # print(reponse.tool_calls)

    agent=Agent()
    agent.chat_loop()


if __name__ == "__main__":
    main()
