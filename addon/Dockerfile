FROM python:3.12-slim
WORKDIR /app
COPY pyproject.toml /app/
COPY pdf_api /app/pdf_api
RUN pip install --no-cache-dir .
EXPOSE 8020
COPY run.py /app/run.py
CMD ["python", "/app/run.py"]
