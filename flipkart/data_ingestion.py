from langchain_astradb import AstraDBVectorStore
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from flipkart.data_converter import DataConverter
# from flipkart.config import Config
import os

class DataIngestor:
	def __init__(self):
		self.embedding = HuggingFaceEndpointEmbeddings(model="BAAI/bge-base-en-v1.5")

		self.vstore = AstraDBVectorStore(
			embedding = self.embedding,
			collection_name = "flipkart",
			api_endpoint = os.getenv("ASTRA_DB_API_ENDPOINT"),
			token = os.getenv("ASTRA_DB_APPLICATION_TOKEN"),
			namespace = os.getenv("ASTRA_DB_KEYSPACE")
		)

	def ingest(self, load_existing=True):
		if load_existing == True:
			return self.vstore
		docs = DataConverter("../data/flipkart_product_review.csv").convert()
		self.vstore.add_documents(docs)
		return self.vstore

if __name__ == "__main__":
	ingestor = DataIngestor()
	ingestor.ingest(load_existing = False)
	
		
		