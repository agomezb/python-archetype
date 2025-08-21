"""Base query classes."""
from abc import ABC
from typing import Any, Dict, List
from uuid import UUID, uuid4


class Query(ABC):
    """Base query class."""
    
    def __init__(self) -> None:
        self.query_id = uuid4()


class QueryResult:
    """Query execution result."""
    
    def __init__(self, success: bool, data: Any = None, message: str = "") -> None:
        self.success = success
        self.data = data
        self.message = message


class PagedQueryResult(QueryResult):
    """Paged query result."""
    
    def __init__(
        self,
        success: bool,
        data: List[Any],
        total: int,
        page: int,
        page_size: int,
        message: str = "",
    ) -> None:
        super().__init__(success, data, message)
        self.total = total
        self.page = page
        self.page_size = page_size
        self.total_pages = (total + page_size - 1) // page_size
