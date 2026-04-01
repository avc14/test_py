FROM python:3.12-slim
WORKDIR /app
COPY log_simulator.py .
CMD ["python", "log_simulator.py"]