from fastapi import FastAPI
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from url_shortner.extensions import Base
from url_shortner.database import get_session
from url_shortner.routes.urls import router as url_router
from url_shortner.routes.users import router as user_router
from url_shortner.extensions import Base, create_engine, engine

from url_shortner.models.url import URL
from url_shortner.models.user import User
def create_app(test_engine=None):

    app = FastAPI(
        title="URL Shortener API",
        description="API for shortening URLs",
        version="1.0.0"
    )
    app.include_router(url_router)
    app.include_router(user_router)
    
    if test_engine:
        
        TestSessionLocal  = sessionmaker(
            bind=test_engine, 
            autoflush=False,
            autocommit = False
        )
        def override_get_session():
            session = TestSessionLocal()
            try:
                yield session
            finally:
                session.close()
        app.dependency_overrides[get_session] = override_get_session
    
    return app
