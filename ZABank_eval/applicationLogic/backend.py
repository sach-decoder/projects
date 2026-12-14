import sys
from pathlib import Path
import sqlite3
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

def chatbot(user_prompt):
    stream = ollama.chat(
        model="gemma3:4b",
        messages=[
            {"role": "system", "content": "You are a concise knowledgeable banking agent who follows standard south african banking practice"},
            {"role": "user", "content": user_prompt}
        ],
        stream=True
    )
    return stream

# def extract_user_info(customer_id):
#     DATABASE_LOCA = "C:/Users/sachi/Downloads/git/ZABank_eval/user_bank_db"
#     with sqlite3.connect(DATABASE_LOCA) as conn:
#         cursor = conn.cursor()
#         customer_info_query = cursor.excecute(
#         """
#         SELECT first_name, last_name, customer_id, pref_language FROM customer_information
#             WHERE customer_id = 's%'; 
#         """, (customer_id))

#         customer_info = cursor.fetchone() 
#     with sqlite3.connect(DATABASE_LOCA) as conn:
#         account_info_query = cursor.excecute(
#             """
#             SELECT customer_id, current_balance, prev_balance, curreny FROM account_information
#                 WHERE customer_id = 's%'; 
#             """, (customer_id))
        
#         account_info = cursor.fetchone() 


prompt = "What is the standard procedure to file for fraud on my account"
model_instruct = "You are a bank consultant wh will concisly answer a customers question, you will include there reference to your each answer"
vec_retrieval = embedding_and_retrieval(prompt)


retrieved_text = "\n\n".join(vec_retrieval["documents"][0])
user_content = f"Context:\n{retrieved_text}\n\nQuestion:\n{prompt}"
output_parts = []
for chunk in chatbot(user_content):
    content = chunk.message.content
    output_parts.append(content)
    print(content, end="", flush=True)
print()
output = "".join(output_parts)
