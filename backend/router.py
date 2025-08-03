from nlq_engine import handle_nlq
from rag_engine import handle_rag
from agent_router import classify_query_with_adk

def route_query(question: str):
    try:
        
        route = classify_query_with_adk(question)
       
        if route == "nlq":
            return handle_nlq(question), "NLQ"
        else:
            return handle_rag(question), "RAG"
            
    except Exception as e:
        return handle_rag(question) + f"\n[Fallback due to error: {str(e)}]", "RAG (Fallback)"
