# Fastgeo

A small FastAPI application that stores addresses with their corresponding coordinates. Basic CRUD can executed as well as searching for nearby addresses based on given coordinates and radius of search.

## Running

- Install dependencies

```
pip install -r requirements.txt
```

- Run application

```
uvicorn app.main:app --reload
```

- Visit application

    - API: [127.0.0.1:8000](http://127.0.0.1:8000)
    - Docs: [127.0.01:8000/docs](http://127.0.01:8000/docs)