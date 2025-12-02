

-----------------------------------------------------------------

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

-----------------------------------------------------------------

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

