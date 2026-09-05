from url_shortner.extensions import SessionLocal

def get_session():

    dbsession = SessionLocal()

    try:
        yield dbsession
    finally:
        dbsession.close()