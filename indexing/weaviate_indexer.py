import weaviate
from weaviate.classes.config import Property, DataType, Configure
import numpy as np

class WeaviateIndexer:
    def __init__(self, index_name='DocumentChunks'):
        self.client = weaviate.connect_to_local()
        self.index_name = index_name

        properties = [
            Property(name="text", data_type=DataType.TEXT),
            Property(name="document", data_type=DataType.TEXT),
            Property(name="user", data_type=DataType.TEXT),
            Property(name="chunk_id", data_type=DataType.TEXT),
            Property(name="parent_id", data_type=DataType.TEXT)
        ]

        try:
            self.collection = self.client.collections.create(
                name=self.index_name,
                properties=properties,
                vector_config=Configure.Vectors.text2vec_openai(model="text-embedding-ada-002")
            )
        except Exception as e:
            print(f"Collection creation failed: {e}")
            self.collection = self.client.collections.get(self.index_name)

    def index_chunks(self, chunks):
        for chunk in chunks:
            embedding = getattr(chunk, 'embedding', None)
            if embedding is not None:
                vector = np.array(embedding, dtype=float).tolist()
                self.collection.data.insert(
                    properties={
                        "text": getattr(chunk, 'text', ''),
                        "document": getattr(chunk, 'document', ''),
                        "user": getattr(chunk, 'user', ''),
                        "chunk_id": getattr(chunk, 'chunk_id', ''),
                        "parent_id": getattr(chunk, 'parent_id', '')
                    },
                    vector=vector
                )