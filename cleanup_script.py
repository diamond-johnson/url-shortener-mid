import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from app.core.database import SessionLocal
from app.repositories.url_repository import URLRepository
from app.services.url_service import URLService

def run_cleanup():
    print("🧹 Starting cleanup process...")
    db = SessionLocal()
    try:
        repo = URLRepository(db)
        service = URLService(repo)
        count = service.cleanup_expired_links()
        print(f"✅ Deleted {count} expired links.")
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    run_cleanup()