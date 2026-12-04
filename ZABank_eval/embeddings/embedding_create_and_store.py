import ollama
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import chromadb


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

    def create_embeddings(self):
        self.response = ollama.embed(
            model="mxbai-embed-large:335m",
            input=self.texts,
        )
        self.embed_array = self.response["embeddings"] 
        return self.embed_array, self.texts 

class VectorDB:
    def __init__(self, iterator):
        self.client = chromadb.Client()

        def store_in_db(self):
            self.collection.add(
                ids=[f'id{i}' for i in range(iterator, len(self.texts))],
                embeddings=[[1.1, 2.3, 3.2], [4.5, 6.9, 4.4], [1.1, 2.3, 3.2]],
                documents=["doc1", "doc2", "doc3"],
                metadatas=[{"chapter": 3, "verse": 16}, {"chapter": 3, "verse": 5}, {"chapter": 29, "verse": 11}],
            )
