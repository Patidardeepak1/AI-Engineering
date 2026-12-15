from pypdf import PdfReader
import hashlib
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma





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

            for i,chunk in enumerate(reterived_chunks):
                print(f"chunk {i+1}:")
                print(f"score: {chunk[1]}")
                print(f'metadata: source : {chunk[0].metadata["source"]}')
                print(f'page : {chunk[0].metadata["page"]}')
                print(f'content : {chunk[0].page_content[:200]}')
                print()

   


if __name__=='__main__':
    main()