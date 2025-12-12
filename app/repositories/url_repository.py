from sqlalchemy.orm import Session
from app.models.url import URLItem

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