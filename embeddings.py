from sentence_transformers import SentenceTransformer
from rag import text_finder, chunk_document
model = SentenceTransformer("all-MiniLM-L6-v2")
#Load the chunks (you already have this).
documents = text_finder()
chunks = chunk_document(documents)
#Turn every chunk into numbers, once, and keep them.
chunk_texts =  [chunk["content"] for chunk in chunks]
chunk_vectors = model.encode(chunk_texts)
from sentence_transformers import util
def search_by_embeddings(question):
#When a question arrives, turn it into numbers with the same model.
    question_vector = model.encode(question)
#Score each chunk by how close it is to the question.
    scores = util.cos_sim(question_vector, chunk_vectors)[0]
    results = []
    for i in range(len(chunks)):
        results.append({"chunk": chunks[i], "score": float(scores[i])})
#Sort by score and return the top 3, in the same shape your keyword search returns (source and text).
    results = sorted(results, key=lambda r: r["score"], reverse=True)
    top = results[:3]
    return [{"source": r["chunk"]["metadata"]["source"], "text": r["chunk"]["content"]} for r in top]
if __name__ == "__main__":
    print(search_by_embeddings("Can I send something back?"))