import dotenv
import os
import string
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.agents import create_agent
from langgraph.checkpoint.postgres import PostgresSaver
import uuid
from langchain.agents.middleware import SummarizationMiddleware


dotenv.load_dotenv()






class Agent:
    def __init__(self,checkpointer):
        self.llm=ChatGroq(
            model='openai/gpt-oss-20b',
            temperature=0.7,
        )

        
       

        self.agent=create_agent(
            model=self.llm,
            tools=[],
            system_prompt='give answer in short',
            checkpointer=checkpointer,
            middleware=[SummarizationMiddleware(
                model=self.llm,
                trigger=('tokens',500),
                keep=("messages",5)
            )]
        )

    def chat_loop(self):
        active_session='session_3'

        while True:
            user_input = input(f"({active_session}) Ask something: (type q to terminate or type ch to change session): ")


            if user_input == 'q':
                print('Good luck')
                break
            
            if user_input=='ch':
                active_session='session_2' if active_session=='session_1' else 'session_1'
                print('Done!')
                continue
            
            config={
                'configurable':{
                    'thread_id':active_session
                }
            }
           
            response=self.agent.invoke(
                {"messages":
            [HumanMessage(content=user_input)]},
            config=config)
           
        

           
            print(response["messages"][-1].content)
        

        config={
                'configurable':{
                    'thread_id':'session_3'
                }
            }
        state=self.agent.get_state(config)
        print(state.values['messages'])


       



def main():
    print(uuid.uuid4())
    db_url=os.environ['DATABASE_URL']

    with PostgresSaver.from_conn_string(db_url) as checkpointer:
        checkpointer.setup()
    

        agent=Agent(checkpointer)
        agent.chat_loop()


if __name__ == "__main__":
    main()
