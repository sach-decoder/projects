from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOCUMENTS_PATH = PROJECT_ROOT / "documents"
CHROMA_PATH = PROJECT_ROOT / "chromadb"
EMBEDDING_MODEL = "mxbai-embed-large"

DOCUMENT_FILES = (
    "code_of_banking_practice.pdf",
    "CODI.pdf",
    "FAIS.pdf",
    "NCA_CPA.pdf",
    "POPIA.pdf",
    "Standard_Bank_Access_to_Information.pdf",
)


class Embedding:
    def __init__(self, file_location):
        from langchain_community.document_loaders import PyPDFLoader
        from langchain_text_splitters import RecursiveCharacterTextSplitter

        self.loader = PyPDFLoader(str(file_location))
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
        import ollama

        self.response = ollama.embed(
            model=EMBEDDING_MODEL,
            input=self.texts,
        )
        self.embed_array = self.response["embeddings"]
        return self.embed_array, self.texts


class VectorDB:
    def __init__(self, path):
        import chromadb

        self.client = chromadb.PersistentClient(path=str(path))
        self.collection = self.client.get_or_create_collection(name="banking_documents")

    def store_in_db(self, texts, embedding_array, doc_number):
        self.collection.upsert(
            ids=[f"doc{doc_number}_chunk{index}" for index in range(len(texts))],
            embeddings=embedding_array,
            documents=texts,
        )

    def query(self, query_embeddings, n_results=3):
        return self.collection.query(
            query_embeddings=query_embeddings,
            n_results=n_results,
        )


def build_index():
    vector_db = VectorDB(CHROMA_PATH)
    for doc_number, filename in enumerate(DOCUMENT_FILES, start=1):
        document = Embedding(DOCUMENTS_PATH / filename)
        texts = document.split_into_chunks()
        embeddings, _ = document.create_embeddings()
        vector_db.store_in_db(texts, embeddings, doc_number)
        print(f"Indexed {filename}")


if __name__ == "__main__":
    build_index()
