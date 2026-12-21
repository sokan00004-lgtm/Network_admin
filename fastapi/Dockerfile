FROM python:3.12-slim

WORKDIR /

RUN pip install --no-cache-dir "fastapi[standard]" asyncpg

COPY fastapi/ fastapi/

EXPOSE 8000

CMD ["fastapi", "run", "fastapi/main.py"]
