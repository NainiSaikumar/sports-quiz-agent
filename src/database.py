import json
import chromadb
from chromadb.utils import embedding_functions

from src.config import CHROMA_DB_PATH, COLLECTION_NAME


class SportsDatabase:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=CHROMA_DB_PATH)

        embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
            model_name="all-MiniLM-L6-v2"
        )

        self.collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME,
            embedding_function=embedding_function
        )

    def load_data(self, json_file="data/sports_facts.json"):
        with open(json_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        if self.collection.count() == 0:
            documents = []
            ids = []
            metadatas = []

            for index, item in enumerate(data):
                documents.append(item["fact"])
                ids.append(str(index))
                metadatas.append({"sport": item["sport"]})

            self.collection.add(
                documents=documents,
                ids=ids,
                metadatas=metadatas
            )

    def search(self, sport, n_results=5):
        results = self.collection.query(
            query_texts=[sport],
            n_results=n_results,
            where={"sport": sport}
        )

        if results["documents"]:
            return results["documents"][0]

        return []