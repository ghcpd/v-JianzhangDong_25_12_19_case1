FROM python:3.14-slim

# Create app directory
WORKDIR /app

# Copy requirements and install
COPY requirements.txt /app/requirements.txt
RUN python -m pip install --upgrade pip \
    && pip install --no-cache-dir -r /app/requirements.txt

# Copy project
COPY . /app

# Default command runs tests
CMD ["/bin/sh", "-c", "./run_test.sh"]
