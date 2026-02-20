from dotenv import load_dotenv
load_dotenv()

from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

DB_PATH = "chroma_db"


class HRRetrieverAgent:
    def __init__(self):
        self.embeddings = OpenAIEmbeddings()
        self.vectordb = Chroma(
            persist_directory=DB_PATH,
            embedding_function=self.embeddings
        )
        self.retriever = self.vectordb.as_retriever(
            search_kwargs={"k": 3}
        )

    def retrieve(self, query: str):
        return self.retriever.invoke(query)
