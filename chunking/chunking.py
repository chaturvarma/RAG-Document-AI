from dataclasses import dataclass, field
from typing import List, Optional
import uuid

@dataclass
class ChildChunk:
    text: str
    parent_id: str
    prev_chunk_id: Optional[str] = None
    next_chunk_id: Optional[str] = None
    document: Optional[str] = None
    user: Optional[str] = None
    chunk_id: str = field(default_factory=lambda: str(uuid.uuid4()))

@dataclass
class ParentChunk:
    children: List[ChildChunk]
    parent_id: str
    concatenated_text: str = field(init=False)
    prev_parent_id: Optional[str] = None
    next_parent_id: Optional[str] = None

    def __post_init__(self):
        self.concatenated_text = " ".join(child.text for child in self.children)