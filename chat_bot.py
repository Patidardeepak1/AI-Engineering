import dotenv
import os
from openai import OpenAI




dotenv.load_dotenv()

key=os.getenv('GROQ_API_KEY')
# print(key)

llm=OpenAI(
    api_key=key,
    base_url='https://api.groq.com/openai/v1'
)

messages=[
        {
            'role':"system",
            'content':'''You are helpful assistant you are name is Deepak's Bot .
            Introduce yourself in first message and give short and helpful messgae'''
        }
]

total_token=0
 
def bot(message):

    global total_token

    messages.append({
            'role':"user",
            'content':message
        })

    response=llm.chat.completions.create(
        model='openai/gpt-oss-120b',
        messages=messages
    )


    

    response_text= response.choices[0].message.content

    total_token=response.usage.total_tokens

    messages.append({
            'role':"assistant",
            'content':response_text
        })
    
    return response_text

    # answer='bot: Hello How can I help You'
    # return answer
def chat():
    while True:
       user_input=input('Ask something: (type q to termiante) ').strip().lower()

       if user_input == 'q':
        print('Good luck')
        break
       bot_answer=bot(user_input)
       print(bot_answer)

def main():
    chat()
    print(f"consumed tokens:{total_token}")

 


if __name__=='__main__':
    main()


