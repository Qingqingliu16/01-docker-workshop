# 01-docker-workshop
My first repo for study docker

# https://github.com/alexeygrigorev/workshops/tree/main/dezoomcamp-docker

---------------------
## Method A: create a “clean” run container (auto-delete when you exit):

docker run --rm -it ubuntu

## A.1 set up container
apt update
apt install -y python3 python3-pip
python3 --version
python3 -V

-------------------------------------------------------
# Method B -- start a temporary container from python:3.13, open an interactive bash shell
docker run --rm -it --entrypoint bash python:3.13

# Mtehod B.1 Start a temporary container from the python:3.13.11-slim image, open an interactive bash shell, !!!  and mount my current folder into the container under a new folder named "work".

docker run --rm -it -v "${PWD}:work" -w /work --entrypoint bash python:3.13.11-slim

# pwd means current folder, which is the host folder (test), -v means Volume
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

# Stop the termial running
Control + C

# it will not disapper in the codespaces but if I want to save it in github I need commit
git status




