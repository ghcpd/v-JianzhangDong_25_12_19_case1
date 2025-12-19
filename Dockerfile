# Dockerfile for reproducing the development environment
FROM python:3.14-slim
WORKDIR /app
COPY requirements.txt ./
RUN python -m pip install --upgrade pip setuptools wheel && \
    pip install --no-cache-dir -r requirements.txt
COPY . /app
CMD ["/bin/bash"]
