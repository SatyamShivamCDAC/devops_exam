FROM python:3.12
WORKDIR /app
COPY tips.csv .
COPY main.py .
CMD ["python", "tips.py"]

