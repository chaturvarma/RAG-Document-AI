from semantic_chunkers import StatisticalChunker
from semantic_router.encoders import HuggingFaceEncoder

class StatisticalSemanticChunker:
    def __init__(
        self,
        encoder_model: str = "all-MiniLM-L6-v2"
    ):
        self.encoder = HuggingFaceEncoder(model_name=encoder_model)
        self.chunker = StatisticalChunker(encoder=self.encoder)

    def split_text(self, text: str):
        """ use self.chunker.print(chunks[0]) to print and check each split"""
        chunks = self.chunker(docs=[text])
        return chunks[0]