

# instalar ferramentas de desenvolvimento

pip install -e ".[dev]"
pip list


# checar codigo limpo

ruff check .
ruff format .

# testing
pytest

# Lint
ruff check .
ruff check . --fix

# Type checking

mypy src

sanity check das tools

### Teste cada ferramenta:

```{python}
FastAPI import
python -c "import fastapi; print(fastapi.__version__)"

Ruff
ruff --version

Pytest
pytest --version
MyPy
mypy --version
```
Se todos responderem → ambiente OK.


# Executar
python -m uvicorn app.main:app --reload
python -m uvicorn app.main:app --reload --app-dir src
python -m uvicorn app.main:app --reload --log-level debug


# Status check And Swagger

http://127.0.0.1:8000/health
http://127.0.0.1:8000/docs


