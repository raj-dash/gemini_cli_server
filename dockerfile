FROM python:3.13-slim

WORKDIR /app

RUN npm install -g @google/gemini-cli

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8820

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8820"]