FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd -m appuser && mkdir /data && chown appuser /data
COPY incidentops incidentops
USER appuser
ENV INCIDENT_DB=/data/incidents.db
EXPOSE 8000
CMD ["uvicorn","incidentops.api:app","--host","0.0.0.0","--port","8000"]
