from dotenv import load_dotenv

load_dotenv()

from graph.graph import app

if __name__ == "__main__":
    print("Hello Advanced RAG")
    result = app.invoke({"question": "what is agent memory?"})

    print("\n" + "="*50)
    print("FINAL ANSWER:\n")
    print(result["generation"])
    print("="*50)