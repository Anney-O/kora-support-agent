from pathlib import Path
docs_folder = Path(__file__).parent  / "docs"
def text_finder():
    documents = []
    for file in docs_folder.glob("*.txt"):
     content = file.read_text(encoding="utf-8")
     documents.append({
        "filename": file.name,
         "content": content
    })
    return documents
def chunk_document(documents):
  chunks = []
  for document in documents:
   paragraphs = document["content"].split("\n\n")
   for paragraph in paragraphs:
      paragraph = paragraph.strip()
      if paragraph:
        chunks.append({
          "content": paragraph,
          "metadata": {
            "source": document["filename"]
          }
        })
  return chunks
FILLER_WORDS = ["how","it", "do", "i", "have", "to", "an", "a", "the", "is", "of", "and", "you", "your", "can", "what","i","to", "an","my", "me","does", "will", "we", "our"]
def search_chunks(question,chunks):
   words = question.lower().strip("?").split()
   kept = []
   results = []
   for word in words:
     clean_version = word.strip("?.,!")
     if clean_version not in FILLER_WORDS:
       kept.append(clean_version)
   for chunk in chunks:
     score = 0
     text = chunk["content"].lower()
     for word in kept:
        if word in text:
          score = score + 1
     results.append({
      "chunk": chunk,
      "score": score
    })
   results = [result for result in results if result["score"] > 0]
   results = sorted(results, key=lambda r: r["score"], reverse=True)
   return results[:3]
def search_docs(question):
  documents = text_finder()
  chunks = chunk_document(documents)
  results = search_chunks(question,chunks) 
  if not results:
      return {"error": "No matching information was found."}
  else:
    new_results = []
    for result in results:
      new_results.append({
        "source": result["chunk"]["metadata"]["source"],
        "text": result["chunk"]["content"]
      })
    return new_results
if __name__ == "__main__":
 docs = text_finder()
 chunks = chunk_document(docs)
 question = "I ordered some bedding five days ago. I've already opened and used it, but I've changed my mind and would like to return it. Can I get a refund?"
 search = search_chunks(question,chunks)
 new = search_docs("I ordered some bedding five days ago. I've already opened and used it, but I've changed my mind and would like to return it. Can I get a refund?")
 print(new[0]["source"])


