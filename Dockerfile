FROM python:3.13-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY pyproject.toml ./
COPY src ./src

RUN pip install --no-cache-dir --root-user-action=ignore .

EXPOSE 8000

CMD ["uvicorn", "personal_ai_agent.main:app", "--host", "0.0.0.0", "--port", "8000"]
