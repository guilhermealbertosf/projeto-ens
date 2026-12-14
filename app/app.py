import json, os, secrets
from pathlib import Path

from flask import Flask, abort, flash, redirect, render_template, request, url_for
from flask_login import LoginManager, UserMixin, current_user, login_required, login_user, logout_user
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from werkzeug.security import check_password_hash, generate_password_hash

db, csrf, login = SQLAlchemy(), CSRFProtect(), LoginManager()
COURSES = {c["slug"]: c for c in json.loads((Path(__file__).parent / "courses.json").read_text("utf-8"))}


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(254), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    progress = db.relationship("Progress", cascade="all, delete-orphan")


class Progress(db.Model):
    user_id = db.Column(db.ForeignKey("user.id"), primary_key=True)
    lesson = db.Column(db.String(80), primary_key=True)


def lesson_ids(course):
    return [f"{course['slug']}:{i}:{j}" for i, n in enumerate(course["niveis"]) for j in range(len(n["licoes"]))]


def done_lessons():
    return {p.lesson for p in current_user.progress} if current_user.is_authenticated else set()


def percent(course, done):
    ids = lesson_ids(course)
    return round(100 * len(done.intersection(ids)) / len(ids)) if ids else 0


def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.getenv("SECRET_KEY") or secrets.token_hex(32),
        SQLALCHEMY_DATABASE_URI=os.getenv("DATABASE_URL", "sqlite:///ens.db"),
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE") == "1",
    )
    app.config.update(config or {})
    db.init_app(app)
    csrf.init_app(app)
    login.init_app(app)
    login.login_view = "entrar"
    login.login_message = "Entre na sua conta para continuar."

    @login.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    @app.get("/")
    def index():
        done = done_lessons()
        return render_template("index.html", courses=COURSES.values(), pct={s: percent(c, done) for s, c in COURSES.items()})

    @app.get("/sobre")
    def sobre():
        return render_template("sobre.html")

    @app.get("/cursos/<slug>")
    def curso(slug):
        course = COURSES.get(slug) or abort(404)
        done = done_lessons()
        return render_template("curso.html", c=course, done=done, pct=percent(course, done))

    @app.post("/cursos/<slug>/licoes/<int:level>/<int:item>")
    @login_required
    def marcar(slug, level, item):
        course = COURSES.get(slug) or abort(404)
        lesson = f"{slug}:{level}:{item}"
        if lesson not in lesson_ids(course):
            abort(404)
        row = db.session.get(Progress, (current_user.id, lesson))
        if row:
            db.session.delete(row)
        else:
            db.session.add(Progress(user_id=current_user.id, lesson=lesson))
        db.session.commit()
        return redirect(url_for("curso", slug=slug, _anchor=f"l{level}-{item}"))

    @app.route("/cadastro", methods=["GET", "POST"])
    def cadastro():
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip().lower()
            password = request.form.get("password", "")
            if not name or len(name) > 80 or "@" not in email or len(email) > 254 or len(password) < 8:
                flash("Informe nome, e-mail válido e senha com pelo menos 8 caracteres.")
            elif User.query.filter_by(email=email).first():
                flash("Este e-mail já tem conta. Use a opção Entrar.")
            else:
                user = User(name=name, email=email, password_hash=generate_password_hash(password))
                db.session.add(user)
                db.session.commit()
                login_user(user)
                return redirect(url_for("index"))
        return render_template("conta.html", novo=True)

    @app.route("/entrar", methods=["GET", "POST"])
    def entrar():
        if request.method == "POST":
            user = User.query.filter_by(email=request.form.get("email", "").strip().lower()).first()
            if user and check_password_hash(user.password_hash, request.form.get("password", "")):
                login_user(user)
                return redirect(url_for("index"))  # sem "next": evita redirecionamento aberto
            flash("E-mail ou senha incorretos.")
        return render_template("conta.html", novo=False)

    @app.post("/sair")
    @login_required
    def sair():
        logout_user()
        return redirect(url_for("index"))

    @app.post("/conta/excluir")
    @login_required
    def excluir():
        db.session.delete(db.session.get(User, current_user.id))
        db.session.commit()
        logout_user()
        flash("Conta e progresso excluídos.")
        return redirect(url_for("index"))

    with app.app_context():
        db.create_all()
    return app
