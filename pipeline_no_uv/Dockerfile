# base Docker image that we will build on
FROM python:3.13.11-slim
# set up our image by installing prerequisites; pandas in this case
RUN pip install pandas pyarrow
# set up the working directory inside the container => if I build in the pipeline folder, app will be the pointer to the pipeline folder
WORKDIR /app
# copy the script to the container. 1st name is source file, 2nd is destination
COPY pipeline.py pipeline.py
# define what to do first when the container runs

# in this example, we will just run the script 
ENTRYPOINT ["python", "pipeline.py"]

# ----------------------------------------------------------------------------
# two way to run this:

# docker build -t test:pandas .   will build the image
# then
# docker run --rm -it test:pandas 12   will run python pipeline.py 12
# OR
# docker run -it --entrypoint bash --rm test:pandas then python  pipeline.py 12
# to go into the container and run commands interactively


# OR in one line (mounting current directory to /app in container):
# docker run --rm -it -v "$PWD:/app" -w /app test:pandas 12  

# Will run python pipeline.py 12; Docker does create and run a container, but it’s temporary:
# container starts
# runs your pipeline (python pipeline.py 12)
# exits
# then Docker deletes that container automatically
# So you won’t see a “running container” afterward, and you can’t “go back into it” later.

