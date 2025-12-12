from sqlalchemy.orm import Session
from app.models.url import URLItem
from datetime import datetime

class URLRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, original_url: str, short_code: str) -> URLItem:
        db_url = URLItem(original_url=str(original_url), short_code=short_code)
        self.db.add(db_url)
        self.db.commit()
        self.db.refresh(db_url)
        return db_url
    
    def get_by_short_code(self, short_code: str) -> URLItem | None:
        return self.db.query(URLItem).filter(URLItem.short_code == short_code).first()
    
    def get_by_original_url(self, original_url: str) -> URLItem | None:
        return self.db.query(URLItem).filter(URLItem.original_url == str(original_url)).first()

    def get_all(self) -> list[URLItem]:
        return self.db.query(URLItem).all()

    def delete_by_code(self, short_code: str) -> bool:
        url_item = self.get_by_short_code(short_code)
        if url_item:
            self.db.delete(url_item)
            self.db.commit()
            return True
        return False

    def delete_expired_links(self, threshold_time: datetime) -> int:
        deleted_count = self.db.query(URLItem).filter(URLItem.created_at < threshold_time).delete()
        self.db.commit()
        return deleted_count