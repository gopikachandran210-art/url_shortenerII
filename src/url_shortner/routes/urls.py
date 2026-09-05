
from fastapi import  Depends, HTTPException, APIRouter
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
from sqlalchemy.orm import Session
import uuid

from url_shortner.database import get_session
from url_shortner.models.url import URL
from url_shortner.services.shortener import encode, has_whitespace, validate_custom_code
from url_shortner.utils.dependencies import get_current_user
from url_shortner.models.user import User



router = APIRouter()

# create body request original url
class URLRequest(BaseModel):
    original_url: HttpUrl
    custom_code:str | None = None

class URLResponse(BaseModel):
    id: int
    original_url: str
    short_code: str
    click_count: int

     

@router.post("/shorten",  status_code=201)    
def shorten_url(data: URLRequest, session:Session = Depends(get_session),current_user: User = Depends(get_current_user)):
    #check white space in the url
    if has_whitespace(str(data.original_url)):
        raise HTTPException(
            status_code=400,
            detail="URL contains whitespace"
        )
    # --------------------------------
    # Custom code validation
    # --------------------------------

    if data.custom_code:
        # validate custom code
        if not validate_custom_code(data.custom_code):
                raise HTTPException(
                    status_code=400,
                    detail="Custom code can contain only letters, numbers, '-' and '_'"
                )
        is_url_exist = session.query(URL).filter(URL.short_code == data.custom_code).first()
        if is_url_exist:
                raise HTTPException(
                        status_code=409,
                        detail="Short code already exist"
                    )
    
    # -------------------------------- 
    # Create temporary record
    # --------------------------------

    temporary_code = f"temp-{uuid.uuid4()}"

    # Create SQLAlchemy URL object
    url_record = URL(original_url =str(data.original_url),
                        short_code = temporary_code, 
                        owner_id=current_user.id)
    # Add obj database session
    session.add(url_record)

    # Insert arow in Database
    session.commit()

    # Refresh object to get generated ID
    session.refresh(url_record)

    # Choose the short code
    if data.custom_code:
        short_code = data.custom_code
        url_record.short_code = short_code
    else:
        short_code = encode(url_record.id)
        url_record.short_code = short_code

    session.commit()
    
    # Return the result
    return {
        "original_url": str(data.original_url),
        "short_code": short_code,
    }


@router.get("/my-urls", response_model= list[URLResponse])
def get_my_urls(current_user: User = Depends(get_current_user), session:Session = Depends(get_session)):
    urls = (
        session.query(URL)
        .filter(URL.owner_id == current_user.id)
        .all())
    return urls



@router.get("/{shortcode}")
def get_route(shortcode:str, session:Session = Depends(get_session)):
        url_record = session.query(URL).filter(URL.short_code == shortcode).first()
        if url_record is None:
            raise HTTPException(
                status_code=404, detail="Short URL not found"
                )
        url_record.click_count += 1
        session.commit()
        return RedirectResponse(url_record.original_url,
                            status_code=302)





