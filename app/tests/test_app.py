import pytest
from app import Progress, User, create_app, db


@pytest.fixture
def app():
    return create_app({"TESTING": True, "WTF_CSRF_ENABLED": False, "SQLALCHEMY_DATABASE_URI": "sqlite://"})


DATA = {"name": "Ana", "email": "ana@exemplo.com", "password": "senha-segura"}


def test_paginas(app):
    c = app.test_client()
    for url in ["/", "/sobre", "/cadastro", "/entrar", "/cursos/portugues", "/cursos/fisica"]:
        assert c.get(url).status_code == 200, url
    assert c.get("/cursos/nada").status_code == 404


def test_senha_com_hash_e_progresso(app):
    c = app.test_client()
    c.post("/cadastro", data=DATA)
    c.post("/cursos/portugues/licoes/0/0")
    with app.app_context():
        assert User.query.one().password_hash != DATA["password"]
        assert Progress.query.count() == 1
    assert "Desmarcar" in c.get("/cursos/portugues").text
    c.post("/conta/excluir")
    with app.app_context():
        assert User.query.count() == Progress.query.count() == 0


def test_protecoes(app):
    c = app.test_client()
    assert c.post("/cursos/portugues/licoes/0/0").status_code == 302
    app.config["WTF_CSRF_ENABLED"] = True
    assert c.post("/cadastro", data=DATA).status_code == 400
