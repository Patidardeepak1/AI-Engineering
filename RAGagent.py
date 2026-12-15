from pypdf import PdfReader
import dotenv
import os
import hashlib
from openai import OpenAI
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

dotenv.load_dotenv()



model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    encode_kwargs={"normalize_embeddings": True},
)


vectorstore=Chroma(
    collection_name="symptoms",
    embedding_function=model,
    persist_directory="./croma",
    collection_metadata={"hnsw:space": "cosine"}
)

client=OpenAI(
    api_key=os.getenv('GROQ_API_KEY'),
    base_url='https://api.groq.com/openai/v1'
)


def llm(query,context):
    system_prompt = f'''You are a medical information assistant. Answer the user's question using ONLY
    the provided source documents below.

      Rules you must follow:
      1. Base your answer ONLY on the provided sources — do not use outside knowledge
      2. If the sources don't contain enough information to answer, say exactly: "I don't have enough information to answer
      this question."
      3. Cite sources using [Source N] notation whenever you use information from them
      4. If sources contradict each other, mention the contradiction
      5. Be concise — answer in 3-5 sentences unless the question requires more detail
      6. Never speculate or make assumptions beyond what the sources say

      Sources:
      {context}'''

    messages=[{"role":"system","content":system_prompt},
                {"role":"user","content":query}]
    
    response=client.chat.completions.create(
        model='openai/gpt-oss-120b',
        temperature=0.7,
        messages=messages
    )

    return response.choices[0].message.content


def generate_id(docs):
    return [
       hashlib.md5(doc.page_content.encode()).hexdigest() for doc in docs
    ]



def read_pdf_file(file_name):
    docs=[]

    reader=PdfReader(file_name)
    
    for i,page in enumerate(reader.pages):
        doc=Document(page_content=page.extract_text() or '', metadata={"source":file_name,"page":i+1})

        docs.append(doc)
    
    return docs
   



def main():
    docs=read_pdf_file('symptoms.pdf')

    splitter=RecursiveCharacterTextSplitter(chunk_size=110,chunk_overlap=10)

    chunks=splitter.split_documents(docs)

    ids=generate_id(chunks)
    # print(ids[0])

    # text=[chunk.page_content for chunk in chunks]

    # vectors=model.embed_documents(text)
    
    # print(len(vectors))
    # print(vectors[0])

    vectorstore.add_documents(chunks,ids=ids)

    # all_docs=vectorstore.get()

    # print(len(all_docs['documents']))

    # print(all_docs['documents'][2])


    while True:
           
            user_input=input('Ask something: (type q to termiante) ').strip().lower()

            if user_input == 'q':
                print('Good luck')
                break
            
            reterived_chunks=vectorstore.similarity_search_with_score(user_input,k=3)

            parts=[]

            for i,(doc,score) in enumerate(reterived_chunks):
                parts.append(f'[source {i+1} | page {doc.metadata.get("page")} | retrieval score: {score:.4f}] \n {doc.page_content}')

            context='\n\n...\n\n'.join(parts)

            print(llm(user_input,context))
            
            
   


if __name__=='__main__':
    main()