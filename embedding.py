import dotenv
from sentence_transformers import SentenceTransformer,util


dotenv.load_dotenv()

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def find_closest(query, sentences):
    embeddings = model.encode(sentences)
    query_embedding = model.encode(query)

    closest_index=0
    closest_score=-1

    for index, vector in enumerate(embeddings):
         simliarity=util.cos_sim(query_embedding,vector).item()

         if simliarity>closest_score:
            closest_index=index
            closest_score=simliarity

    return sentences[closest_index]


def main():
    sentences = [
    "That is a happy person",
    "That is a happy dog",
    "That is a very happy person",
    "Today is a sunny day"
    ]

    query="I am felling great today"

    # closest_sentence=find_closest(query,sentences)

    # print(closest_sentence)


    embeddings = model.encode(sentences)
    query_embedding = model.encode(query)

    result = util.semantic_search(query_embedding, embeddings, top_k=2)
    print(result)
    # embeddings = model.encode(sentences)
    # print(embeddings.shape)
  


if __name__=="__main__":
    main()
