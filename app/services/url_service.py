import string
import random
from datetime import datetime, timedelta
from typing import List
from app.repositories.url_repository import URLRepository
from app.models.url import URLItem
from app.core.config import settings

class URLService:
    def __init__(self, repository: URLRepository):
        self.repository = repository

    def _generate_short_code(self, length: int = 6) -> str:
        chars = string.ascii_letters + string.digits
        return ''.join(random.choices(chars, k=length))

    def create_short_link(self, original_url: str) -> URLItem:
        existing_url = self.repository.get_by_original_url(original_url)
        if existing_url:
            return existing_url
        code = self._generate_short_code()
        while self.repository.get_by_short_code(code):
            code = self._generate_short_code()
        return self.repository.create(original_url, code)

    def get_original_url(self, short_code: str) -> str | None:
        url_item = self.repository.get_by_short_code(short_code)
        if url_item:
            return url_item.original_url
        return None

    def list_all_links(self) -> List[URLItem]:
        return self.repository.get_all()

    def delete_link(self, short_code: str) -> bool:
        return self.repository.delete_by_code(short_code)

    def cleanup_expired_links(self) -> int:
        cutoff_time = datetime.now() - timedelta(minutes=settings.APP_TTL_MINUTES)
        return self.repository.delete_expired_links(cutoff_time)