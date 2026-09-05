import uvicorn

from url_shortner import create_app


# Import models so SQLAlchemy knows about them


app = create_app()

if __name__ == "__main__":
    uvicorn.run(
        "run:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )