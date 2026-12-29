# Topic: 1.4.3 Docker
# Build: docker build -t py-hello stage01_programming/20_docker
# Run  : docker run --rm -e NAME=Ravi py-hello
FROM python:3.12-slim
# slim = small base image with Python already inside

WORKDIR /app
# all next commands run inside /app

COPY app.py .
# copy our file into the image (real apps: copy requirements first, for faster builds)

CMD ["python", "app.py"]
# the command that runs when the container starts
