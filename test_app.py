from app import app


def test_accueil():
    reponse = app.test_client().get("/")
    assert reponse.status_code == 404
