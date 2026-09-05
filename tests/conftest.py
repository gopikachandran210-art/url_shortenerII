import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from url_shortner import create_app
from url_shortner.extensions import Base


TEST_DATABASE_URL = (
    "postgresql+psycopg://postgres:123456789"
    "@localhost:5432/url_test_db"
)



@pytest.fixture
def test_engine():

    engine = create_engine(TEST_DATABASE_URL)

    Base.metadata.create_all(bind=engine)

    yield engine

    Base.metadata.drop_all(bind=engine)

    engine.dispose()

@pytest.fixture
def db(test_engine):

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False
    )

    session = TestingSessionLocal()

    try:
        yield session
    finally:
        session.close()
        
@pytest.fixture
def client(test_engine):

    app = create_app(test_engine=test_engine)

    with TestClient(app) as client:
        yield client