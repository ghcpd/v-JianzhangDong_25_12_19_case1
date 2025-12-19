FROM python:3.14-slim

WORKDIR /app

# Install system deps for some packages (lxml, numpy/scipy may need headers)
RUN apt-get update && apt-get install -y build-essential libxml2-dev libxslt-dev libffi-dev && rm -rf /var/lib/apt/lists/*

COPY requirements.txt ./
RUN pip install --upgrade pip && pip install --no-cache-dir -r requirements.txt

COPY . /app

CMD ["/bin/bash", "./run_test.sh"]
