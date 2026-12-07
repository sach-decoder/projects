import ollama
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import chromadb

EMBEDDING_MODEL = "mxbai-embed-large"


class Embedding:
    def __init__(self, file_location):
        self.loader = PyPDFLoader(file_location)
        self.pages = self.loader.load()
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=300,
            chunk_overlap=30,
            length_function=lambda text: len(text.split()),
            is_separator_regex=False,
        )

    def split_into_chunks(self):
        self.chunks = self.text_splitter.split_documents(self.pages)
        self.texts = [chunk.page_content for chunk in self.chunks]
        return self.texts

    def create_embeddings(self):
        self.response = ollama.embed(
            model=EMBEDDING_MODEL,
            input=self.texts,
        )
        self.embed_array = self.response["embeddings"]
        return self.embed_array, self.texts

class VectorDB:
    def __init__(self, path):
        self.client = chromadb.PersistentClient(path=path)
        self.collection = self.client.get_or_create_collection(name="banking_documents")

    def store_in_db(self, texts, embedding_array, doc_number):
        i = 0
        try:
            self.collection.add(
                ids=[f'id{doc_number}_chunk{i}' for i in range(i, len(texts))],
                embeddings=embedding_array,
                documents=texts
            )
            print(self.collection.peek())

        except Exception as e:
            print(f'There was a error adding to the database: {e}')

# Code of banking practice embeddings and vector db storage
document1_initialize = Embedding("C:/Users/sachi/OneDrive/Desktop/ZABank_eval/documents/code_of_banking_practice.pdf")
document1_texts = document1_initialize.split_into_chunks()
document1_embed_array, document1_texts = document1_initialize.create_embeddings()

# corporation for deposit insurance embeddings and vector db storage
document2_initialize = Embedding("C:/Users/sachi/OneDrive/Desktop/ZABank_eval/documents/CODI.pdf")
document2_texts = document2_initialize.split_into_chunks()
document2_embed_array, document2_texts = document2_initialize.create_embeddings()

# FAIS embeddings and vector db storage
document3_initialize = Embedding("C:/Users/sachi/OneDrive/Desktop/ZABank_eval/documents/FAIS.pdf")
document3_texts = document3_initialize.split_into_chunks()
document3_embed_array, document3_texts = document3_initialize.create_embeddings()

# NCA_CPA embeddings and vector db storage
document4_initialize = Embedding("C:/Users/sachi/OneDrive/Desktop/ZABank_eval/documents/NCA_CPA.pdf")
document4_texts = document4_initialize.split_into_chunks()
document4_embed_array, document4_texts = document4_initialize.create_embeddings()

# POPIA embeddings and vector db storage
document5_initialize = Embedding("C:/Users/sachi/OneDrive/Desktop/ZABank_eval/documents/POPIA.pdf")
document5_texts = document5_initialize.split_into_chunks()
document5_embed_array, document5_texts = document5_initialize.create_embeddings()

# standard bank access to information embeddings and vector db storage
document6_initialize = Embedding("C:/Users/sachi/OneDrive/Desktop/ZABank_eval/documents/Standard_Bank_Access_to_Information.pdf")
document6_texts = document6_initialize.split_into_chunks()
document6_embed_array, document6_texts = document6_initialize.create_embeddings()

vectordb_doc1 = VectorDB("C:/Users/sachi/Downloads/git/ZABank_eval/chromadb")
doc1_store_in_db = vectordb_doc1.store_in_db(document1_texts, document1_embed_array, 1)
vectordb_doc2 = VectorDB()
doc2_store_in_db = vectordb_doc2.store_in_db(document2_texts, document2_embed_array, 2)
vectordb_doc3 = VectorDB()
doc3_store_in_db = vectordb_doc3.store_in_db(document3_texts, document3_embed_array, 3)
vectordb_doc4 = VectorDB()
doc4_store_in_db = vectordb_doc4.store_in_db(document4_texts, document4_embed_array, 4)
vectordb_doc5 = VectorDB()
doc5_store_in_db = vectordb_doc5.store_in_db(document5_texts, document5_embed_array, 5)
vectordb_doc6 = VectorDB()
doc6_store_in_db = vectordb_doc6.store_in_db(document6_texts, document6_embed_array, 6)
