from sentence_transformers import SentenceTransformer
import numpy as np

class Embedder:
    def __init__(self, model_name='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)

    def embed_text(self, text: str) -> np.ndarray:
        embedding = self.model.encode(text, convert_to_numpy=True)
        return np.array(embedding, dtype=np.float32)

    def embed_chunks(self, chunks: list) -> list:
        dim = self.model.get_sentence_embedding_dimension()
        if dim is None:
            raise ValueError("Model embedding dimension is not available.")
        
        for chunk in chunks:
            if hasattr(chunk, 'text') and chunk.text:
                chunk.embedding = self.embed_text(chunk.text)
            else:
                chunk.embedding = np.zeros((dim,), dtype=np.float32)
        return chunks
