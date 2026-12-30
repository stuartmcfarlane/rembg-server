# rembg server

## Quick start

To get the app running in your machine

```bash
. .source
python app.py
```

The port is read from `PORT` in `.env` (default 3001):

```bash
# .env
export PORT=3001
```

It listens on `127.0.0.1` only. There is no authentication, so it must not be
reachable from outside the host; image-bucket calls it over `localhost`.

To get the app running in docker

```bash
docker compose up --build
```

## Updating the dependencies

`requirements.in` lists what the app asks for, `requirements.txt` every package
at an exact version. The hosts install `requirements.txt` on each deploy. To
move to newer versions, resolve it again on the hosts' Python version (3.11):

```bash
docker run --rm --platform linux/amd64 -v "$PWD:/src" -w /src python:3.11-slim-bookworm sh -c '
  pip install -q -r requirements.in && pip freeze > requirements.new'
{ sed -n '/^#/p' requirements.txt; cat requirements.new; } > requirements.tmp
mv requirements.tmp requirements.txt && rm requirements.new
```
