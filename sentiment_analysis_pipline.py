import dotenv
import os
from openai import OpenAI
from transformers import pipeline

dotenv.load_dotenv()


class Analyzer:
    def __init__(self):
        self.classifier = pipeline('zero-shot-classification','typeform/distilbert-base-uncased-mnli')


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
        labels=['health','sport','technology']

        result=self.classifier(text,candidate_labels=labels)

        return result



def main():
    print('hell0')
    analyzer=Analyzer()
    sentiment=analyzer.sentiment_analysis('his body is fit and healthy');
    print(sentiment)
    



if __name__=='__main__':
    main()
