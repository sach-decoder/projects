import sys
from pathlib import Path
import sqlite3
from typing import Any
import ollama

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))
# from embeddings.embedding_create_and_store import Embedding
from embeddings.embedding_create_and_store import VectorDB

def embedding_and_retrieval(user_prompt):
    vector_intiliaze = VectorDB("C:/Users/sachi/Downloads/git/ZABank_eval/chromadb")

    prompt_embedding = ollama.embed(
    model="mxbai-embed-large",
    input=user_prompt,
    ).embeddings

    results = vector_intiliaze.query(
        query_embeddings=prompt_embedding,
        n_results=3
    )

    return results

def chatbot(user_prompt: str):
    stream = ollama.chat(
        model="gemma3:4b",
        messages=[
            {"role": "system", "content": "You are a concise knowledgeable banking agent who follows standard south african banking practice"},
            {"role": "user", "content": user_prompt}
        ],
        stream=True
    )
    return stream

DATABASE_LOCA = "C:/Users/sachi/Downloads/git/ZABank_eval/user_bank_db/user_info_db.db"
def extract_user_info(customer_id: int):
    with sqlite3.connect(DATABASE_LOCA) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT first_name, last_name, customer_id, pref_language 
            FROM customer_information 
            WHERE customer_id = ?;
            """, 
            (customer_id,)
        )
        customer_info = cursor.fetchone()

    with sqlite3.connect(DATABASE_LOCA) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """
            SELECT customer_id, current_balance, prev_balance, currency FROM account_information
                WHERE customer_id = ?; 
            """, (customer_id, )
            )
        
        account_info = cursor.fetchone() 

    return customer_info, account_info


prompt = "Calculate my current balance - my previous balance. "

model_instruct = """
                 You are a short consise, brief and friendly bank Question asnwer consultant.
                 You will recieve Context - this will involve banking documentation. User_Bank_Data - first tuple will contain:
                 firstname, lastname, custmomer_id and preffred language in that order. 
                 second tuple will contain: customer_id, currrent balance, previous balance and currency in that order. 
                 Finally you will recieve a user prompt, which may contain a question or instruction."""

vec_retrieval = embedding_and_retrieval(prompt)
user_data = extract_user_info(10)

def result_generate(vec_retrieval: dict[str, Any] | str, user_dbdata: str, prompt: str) -> str:
    if isinstance(vec_retrieval, str):
        retrieved_text = vec_retrieval
    else:
        documents = vec_retrieval.get("documents")
        retrieved_text = "\n\n".join(documents[0]) if documents and documents[0] else ""
    user_content = f"Context:\n{retrieved_text}\n\n User_Bank_Data: \n {user_dbdata}\n\nQuestion:\n{prompt}"
    output_parts = []
    for chunk in chatbot(user_content):
        content = chunk.message.content
        output_parts.append(content)
        # print(content, end="", flush=True)
    # print()
    output = "".join(output_parts)
    # return output
