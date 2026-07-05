from template import EmbRag

if __name__ == "__main__":
    docs = r"C:\Users\fatib\OneDrive\Desktop\VS Code\Gen AI\RAG\Docs"
    faiss = r"C:\Users\fatib\OneDrive\Desktop\VS Code\Gen AI\RAG\Faiss"
    rag = EmbRag(docs, faiss)

    print("RAG index created. Enter a query or type 'exit'.")
    while True:
        query = input("Query> ").strip()
        if not query or query.lower() == 'exit':
            break
        results = rag.queryDB(query)
        if not results:
            print("No relevant documents found.")
            continue
        for idx, item in enumerate(results, 1):
            print(f"\nResult {idx}: {item['doc']} (chunk {item['id']})")
            print(item['content'][:1000])
            print("---")
