from template import EmbRag

docs = r"C:\Users\fatib\OneDrive\Desktop\VS Code\Gen AI\RAG\Docs"
faiss = r"C:\Users\fatib\OneDrive\Desktop\VS Code\Gen AI\RAG\Faiss"

obj = EmbRag(docs, faiss)
ans = obj.queryDB("When did US got independence")
print(ans[0])