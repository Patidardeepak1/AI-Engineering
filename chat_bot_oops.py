import dotenv
import os
from openai import OpenAI
import tiktoken
from transformers import AutoTokenizer


dotenv.load_dotenv()


class ChatBot:
    def __init__(self):
        self.llm=OpenAI(
            api_key=os.getenv('GROQ_API_KEY'),
            base_url='https://api.groq.com/openai/v1'
        )

        self.messages=[
                {
                    'role':"system",
                    'content':'''You are helpful assistant you are name is Deepak's Bot .
                    Introduce yourself in first message and give short and helpful messgae'''
                }
        ]

        self.total_tokens=0
        self.input_tokens=0
        self.output_tokens=0
        self.iterations=0
    
    def summarize_messages(self):
        if self.iterations%5!=0:
            return

        system_messages = [m for m in self.messages if m['role'] == 'system']

        other_messages = [m for m in self.messages if m['role'] != 'system']

        early_message ,last_message=(other_messages[0:5],other_messages[5:])

        response=self.llm.chat.completions.create(
            model='openai/gpt-oss-120b',
            messages=[{
             'role':'system',
             'content':'summarize this messages concisley,keeping the main facts and decisions'
            },*early_message],
        )


        summarized_messages={
            'role':'system',
            'content':'''This is summury of five erly messages:
             {response.choices[0].message.content}
            '''
        }

        self.messages=[*system_messages,summarized_messages,*last_message]


        print('summarizes is succesfull')


        

    
    def trim_messages(self, max_number=4):
        if len(self.messages) < max_number:
            return

        system_messages = [m for m in self.messages if m['role'] == 'system']

        other_messages = [m for m in self.messages if m['role'] != 'system']

        trimmed_messages = other_messages[-max_number:]
        self.messages = [*system_messages, *trimmed_messages]



    def bot(self,message):

        self.messages.append({
                'role':"user",
                'content':message
            })

        response=self.llm.chat.completions.create(
            model='openai/gpt-oss-120b',
            messages=self.messages,
            stream=True
        )

        response_text=''

        for chunk in response:
            if chunk.choices:
                delta=chunk.choices[0].delta.content
                if delta:
                    print(delta,end=' ',flush=True)
                    response_text+=delta
            if chunk.usage:
                self.total_tokens+=chunk.usage.total_tokens
                self.input_tokens+=chunk.usage.prompt_tokens
                self.output_tokens+=chunk.usage.completion_tokens

        # response_text= response.choices[0].message.content

        # self.total_tokens+=response.usage.total_tokens
        # self.input_tokens+=response.usage.prompt_tokens
        # self.output_tokens+=response.usage.completion_tokens
        print()
        self.messages.append({
                'role':"assistant",
                'content':response_text
            })
        
        # self.trim_messages()
        self.summarize_messages()
        
        return response_text

    def chat(self):
        encoding=tiktoken.get_encoding('cl100k_base')
        # encoding=AutoTokenizer.from_pretrained("meta-llama/Llama-3.1-8B")
        while True:
            self.iterations+=1
            user_input=input('Ask something: (type q to termiante) ').strip().lower()

            if user_input == 'q':
                print('Good luck')
                break
            token_count=len(encoding.encode(user_input))
            print(token_count)
            if(token_count>10):
                print("your are prompt is to long please keep it small")
                continue
             
            self.bot(user_input)
            # print(bot_answer)
    

    def report(self):
        for message in self.messages:
            print(message)
        
        print(f"consumed tokens: {self.total_tokens}")

        print(f"$ {(self.input_tokens*0.05+self.output_tokens*0.08)/1_000_000}")

    


def main():
   bot=ChatBot()
   bot.chat()
   bot.report()

   


 


if __name__=='__main__':
    main()


