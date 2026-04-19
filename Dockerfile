#Base image
FROM python:3.14.0-slim

#working directory
WORKDIR /app

#copy requirements and dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

#copy rest of application code
COPY . .

#expose the application port
EXPOSE 8000

#command to start FastAPI application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]