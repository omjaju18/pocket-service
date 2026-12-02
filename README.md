# Pocket Service

A tiny HTTP service packaged for local use. It uses only Python's standard library and needs no cloud account.

## Run it

Install Docker Desktop (with Compose), then from this directory run:

```sh
docker compose up --build -d
```

Compose starts the service on [http://localhost:8080](http://localhost:8080), checks `/healthz`, and restarts the container if its process exits. Check health with:

```sh
docker compose ps
curl http://localhost:8080/healthz
```

The health endpoint returns `{"status":"ok"}`; Compose reports `healthy` after its check succeeds. Try the other endpoint with `curl 'http://localhost:8080/api/greet?name=Ada'`; it returns `{"message":"Hello, Ada!"}`. Omit `name` to greet a stranger. Names must be 1–80 characters.

Stop with `docker compose down`.

## Test

With Python 3.12 or newer installed, run `python -m unittest -v`.

## Operational note

I would alert on repeated container restarts: they indicate the service is crashing often enough that Compose recovery may not keep it usable. This demo has no external dependencies, persistent data, or authentication.

## One thing I'd change

For a real service, I would replace `http.server` with a production-grade server and add structured request metrics before adding more endpoints.
