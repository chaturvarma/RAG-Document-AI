from parsing.parser_docling import Parser
from splitting.statistical_sc import StatisticalSemanticChunker
from chunking.chunking import ChildChunk, ParentChunk
from embedding.embedder import Embedder
from indexing.weaviate_indexer import WeaviateIndexer
import uuid

class Controller:
    def __init__(self, documents_path='documents', user_id='default_user'):
        self.documents_path = documents_path
        self.parser = Parser(self.documents_path)
        self.chunker = StatisticalSemanticChunker()
        self.user_id = user_id
        self.embedder = Embedder()
        self.indexer = WeaviateIndexer()

    def start(self):
        pdf_files = self.parser.load_pdfs()
        all_parsed_data = {}

        for pdf_file in pdf_files:
            content = self.parser.parse_pdf(pdf_file)
            chunks = self.chunker.split_text(content)

            child_chunks = []
            prev_child_id = None

            for chunk_obj in chunks:
                chunk_text = " ".join(chunk_obj.splits)
                child = ChildChunk(
                    text=chunk_text,
                    parent_id=str(uuid.uuid4()),
                    prev_chunk_id=prev_child_id,
                    document=pdf_file,
                    user=self.user_id
                )
                if prev_child_id is not None:
                    child_chunks[-1].next_chunk_id = child.chunk_id
                child_chunks.append(child)
                prev_child_id = child.chunk_id
                
                
            self.embedder.embed_chunks(child_chunks)

            parent_chunks = []
            parent_prev_id = None
            group_size = 5

            for i in range(0, len(child_chunks), group_size):
                group = child_chunks[i:i + group_size]
                parent_id = str(uuid.uuid4())
                
                for child in group:
                    child.parent_id = parent_id

                parent_chunk = ParentChunk(
                    children=group,
                    parent_id=parent_id,
                    prev_parent_id=parent_prev_id
                )

                if parent_prev_id and parent_chunks:
                    parent_chunks[-1].next_parent_id = parent_id

                parent_chunks.append(parent_chunk)
                parent_prev_id = parent_id

            all_parsed_data[pdf_file] = {
                "child_chunks": child_chunks,
                "parent_chunks": parent_chunks
            }
            
            self.indexer.index_chunks(child_chunks)

        return all_parsed_data