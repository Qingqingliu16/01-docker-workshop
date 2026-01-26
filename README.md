# 01-docker-workshop
My first repo for study docker

# https://github.com/alexeygrigorev/workshops/tree/main/dezoomcamp-docker

---------------------
##  Method A: create a “clean” run container (auto-delete when you exit):

docker run --rm -it ubuntu

## A.1 set up container
apt update
apt install -y python3 python3-pip
python3 --version
python3 -V

-------------------------------------------------------
## Method B -- start a temporary container from python:3.13, open an interactive bash shell
docker run --rm -it --entrypoint bash python:3.13

## Mtehod B.1 Start a temporary container from the python:3.13.11-slim image, open an interactive bash shell, !!!  and mount my current folder into the container under a new folder named "work".

docker run --rm -it -v "${PWD}:work" -w /work --entrypoint bash python:3.13.11-slim

## pwd means current folder, which is the host folder (test), -v means Volume
# usually the container is in the root, so create a folder "work" to wrap all the scripts under the test folder (because now we are under test) => Root=> work=> script.py
-----------------------------------------------------
## check what container is inside the docker:
docker ps -a
## show all the container id
docker ps -aq

## run the exit container:

docker start -ai f4ed8b4e6305

## Exist container
Exist

## Delete a container
docker rm f4ed8b4e6305    -- delete specific one
docker rm `docker ps -aq`  --delete all

------------------------------------------------
## mouted a volume: the file created is only on host, we need to mounted so it will copy into container

docker run -v $(pwd):/work ubuntu

## now: host: file1.txt
## after mounted: container: /work/file1.txt

--------------------------------------------------
## print current path
echo $(pwd)/test

## create a empty file if it not exit (linux)
touch file1.txt

## write "hello from host" into file1.txt
echo "hello from host" > file1.txt

## prints the content of file1.txt to the terminal.
cat file1.txt

<!-- | Command          | Meaning               |
| ---------------- | --------------------- |
| `touch file.txt` | Make sure file exists |
| `cat file.txt`   | Show file content     |
| `>`              | overwrite file        |
| `>>`             | append to file        | -->

## Tells the Python interpreter to:open script.py, read the code top to bottom, and execute it
python script.py

## Stop the termial running
Control + C

## it will not disapper in the codespaces but if I want to save it in github I need commit
git status

# UV Pipeline

pip install uv 
which python
## /home/codespace/.python/current/bin/python
which uv
## /home/codespace/.python/current/bin/uv
uv init --python=3.13
## now we use uv to define a basic python we gonna use, not the local python
---------
uv run which python   --> this is just to check, 
## Using CPython 3.13.11
## Creating virtual environment at: .venv
## /workspaces/01-docker-workshop/.venv/bin/python
uv run python -V
## Python 3.13.11
--------------
uv run python pipeline.py 10  --> this is enough to build .venv
## If .venv already exists, re-run the same UV run will reuse it (no need to recreate).


# Dockerfile:

## Start with slim Python 3.13 image
FROM python:3.13.10-slim
## Copy uv binary from official uv image (multi-stage build pattern)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

## Set working directory
WORKDIR /app

## Add virtual environment to PATH so we can use installed packages
ENV PATH="/app/.venv/bin:$PATH"

## Copy dependency files first (better layer caching)
COPY "pyproject.toml" "uv.lock" ".python-version" ./
## this step will make uv creates the venv at /app/.venv and installs dependencies from lock file into it.
RUN uv sync --locked
## Copy application code
COPY pipeline.py pipeline.py
## Set entry point
ENTRYPOINT ["python", "pipeline.py"]

## create the .venv in docker
docker build -t pipeline:uv .

## A: run it in container with integrated shell (entrypoint)
docker run --rm -it --entrypoint bash pipeline:uv
python pipeline.py 10
ls -la

## B: run it directedly from outside, with mount volumn or not (-v "$PWD:/app" -w /app)
docker run --rm -v "$PWD:/app" -w /app pipeline:uv 10

## show all the images build in dockers
docker images    

## create a postgreSQL DB
docker run -it --rm \
  -e POSTGRES_USER="root" \
  -e POSTGRES_PASSWORD="root" \
  -e POSTGRES_DB="ny_taxi" \
  -v ny_taxi_postgres_data:/var/lib/postgresql \
  -p 5432:5432 \
  postgres:18

## connect to postgreSQL
cd pipeline_with_uv
source /workspaces/01-docker-workshop/pipeline_with_uv/.venv/bin/activate
## add tool pgcli to help connect
uv add -- dev pgcli
## connect 
uv run pgcli -h localhost -p 5432 -u root -d ny_taxi
Password for root:
## quick Shut down
Ctrl + C
