from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.repositories.url_repository import URLRepository
from app.services.url_service import URLService
from app.schemas.url import URLCreate, URLResponse, URLInfo, URLListResponse

router = APIRouter()

def get_repository(db: Session = Depends(get_db)) -> URLRepository:
    return URLRepository(db)

def get_service(repo: URLRepository = Depends(get_repository)) -> URLService:
    return URLService(repo)

@router.post("/urls", response_model=URLResponse, status_code=status.HTTP_201_CREATED)
def create_url(url_data: URLCreate, service: URLService = Depends(get_service)):
    new_url = service.create_short_link(str(url_data.original_url))
    return URLResponse(status="success", data=URLInfo.model_validate(new_url))

@router.get("/u/{short_code}", response_class=RedirectResponse, status_code=status.HTTP_307_TEMPORARY_REDIRECT)
def redirect_to_url(short_code: str, service: URLService = Depends(get_service)):
    original_url = service.get_original_url(short_code)
    if original_url:
        return RedirectResponse(url=original_url, status_code=status.HTTP_307_TEMPORARY_REDIRECT)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"status": "failure", "message": "URL not found"})

@router.get("/urls", response_model=URLListResponse, status_code=status.HTTP_200_OK)
def get_all_links(service: URLService = Depends(get_service)):
    links = service.list_all_links()
    data = [URLInfo.model_validate(link) for link in links]
    return URLListResponse(status="success", data=data)

@router.delete("/urls/{short_code}", status_code=status.HTTP_200_OK)
def delete_link(short_code: str, service: URLService = Depends(get_service)):
    is_deleted = service.delete_link(short_code)
    if is_deleted:
        return {"status": "success", "message": "URL deleted successfully"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"status": "failure", "message": "URL not found"})