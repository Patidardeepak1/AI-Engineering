import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()


class Analyzer:
    def __init__(self):
        self.llm=OpenAI(
            api_key=os.getenv('GROQ_API_KEY'),
            base_url='https://api.groq.com/openai/v1'
        )

        self.messages=[
                {
                    'role':"system",
                    'content':'''classify the sentiment of text as positive negative and netural'''
                },
                {
                    'role':"user",
                    'content':'''awuful'''
                },
                {
                    'role':"assistant",
                    'content':'sentiment:positive'
                },
                {
                    'role':"user",
                    'content':'nothing intrested'
                },
                {
                    'role':"assistant",
                    'content':'sentiment:negative'
                },
                {
                    'role':"user",
                    'content':'as usual noting special'
                },
                {
                    'role':"assistant",
                    'content': 'sentiment: neutral',
                },
        ]
    

    def sentiment_analysis(self,text):
        response=self.llm.chat.completions.create(
            model='openai/gpt-oss-120b',
            temperature=0.1,
            messages=[{
             'role':'user',
             'content':text
            },*self.messages],
        )

        return response.choices[0].message.content



def main():
    print('hell0')
    analyzer=Analyzer()
    sentiment=analyzer.sentiment_analysis('the movie is perfect');
    print(sentiment)
    



if __name__=='__main__':
    main()
