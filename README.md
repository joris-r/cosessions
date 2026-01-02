

## Premier essai avec Flask

Notes

~~~
https://docs.astral.sh/uv/

curl -LsSf https://astral.sh/uv/install.sh | sh

uv init cosessions

uv add flask

# cf https://flask.palletsprojects.com/en/stable/quickstart/
# faire un fichier app.py

flaks run

# Debug / Dev mode !
flask --app hello run --debug


# https://pypi.org/project/Flask-SQLAlchemy/
# https://flask-sqlalchemy.readthedocs.io/en/stable/quickstart/

uv add flask-sqlalchemy


# https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world
# faire un package app
# fichier routes.py
# config

# https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-iv-database
# model

uv add flask-migrate
uv add python-dotenv

uv run flask db init
uv run flask db migrate -m "users table"
uv run flask db upgrade
~~~



Python

~~~
from typing import Optional
import sqlalchemy as sa
import sqlalchemy.orm as so
from app import db
from datetime import datetime, timezone, time

class User(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    username: so.Mapped[str] = so.mapped_column(sa.String(64), index=True,
                                                unique=True)
    email: so.Mapped[str] = so.mapped_column(sa.String(120), index=True,
                                             unique=True)
    password_hash: so.Mapped[Optional[str]] = so.mapped_column(sa.String(256))

    def __repr__(self):
        return '<User {}>'.format(self.username)


class Status(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    label: so.Mapped[str] = so.mapped_column(sa.String(25))

class Slot(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    year: so.Mapped[int] = so.mapped_column()
    week: so.Mapped[int] = so.mapped_column()
    day: so.Mapped[int] = so.mapped_column()
    start_at : so.Mapped[time] = so.mapped_column()

class Register(db.Model):
    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    slot_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(Slot.id))
    user_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(User.id))
    status_id: so.Mapped[int] = so.mapped_column(sa.ForeignKey(Status.id))
    times
~~~


## Deuxième essai

~~~
uv init
uv add litestar --extra standard
~~~

https://docs.litestar.dev/2/#minimal-example

uv run litestar run --reload --debug


http://localhost:8000
http://localhost:8000/schema (for ReDoc),
http://localhost:8000/schema/swagger (for Swagger UI),
http://localhost:8000/schema/elements (for Stoplight Elements)
http://localhost:8000/schema/rapidoc (for RapiDoc)


https://docs.litestar.dev/2/usage/templating.html

# Ajout de template de base

https://pypi.org/project/Jinja2/
https://github.com/pallets/jinja
https://jinja.palletsprojects.com/en/stable/


==> Prochaine étape : ajouter les styles CSS
