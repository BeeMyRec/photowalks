# === Stage 11: Постраничный вывод ===
# Project: PhotoWalks
from typing import List, Dict, Any, Optional


class Pagination:
    """Holds and applies pagination parameters to a walk list."""

    def __init__(self, page: int = 1, page_size: int = 10):
        self.page = self._normalize_page(page)
        self.page_size = self._normalize_page_size(page_size)

    @staticmethod
    def _normalize_page(page: int) -> int:
        if page <= 0:
            return 1
        return page

    @staticmethod
    def _normalize_page_size(page_size: int) -> int:
        if page_size <= 0:
            return 10
        return page_size

    def total_pages(self, total_items: int) -> int:
        if total_items <= 0:
            return 0
        return max(1, (total_items + self.page_size - 1) // self.page_size)

    def slice_indices(self, total_items: int) -> tuple[int, int]:
        start = (self.page - 1) * self.page_size
        end = start + self.page_size
        return max(0, start), min(end, total_items)

    def apply(self, walks: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        start, end = self.slice_indices(len(walks))
        return walks[start:end]

    def metadata(self, total_items: int) -> Dict[str, int]:
        return {
            "page": self.page,
            "page_size": self.page_size,
            "total_items": total_items,
            "total_pages": self.total_pages(total_items),
            "has_next": self.page < self.total_pages(total_items),
            "has_prev": self.page > 1,
        }


def paginate_walks(walks: List[Dict[str, Any]], page: int, page_size: int) -> Dict[str, Any]:
    pagination = Pagination(page, page_size)
    return {
        "walks": pagination.apply(walks),
        "meta": pagination.metadata(len(walks)),
    }
