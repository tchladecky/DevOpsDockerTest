FROM python:3.9-slim

WORKDIR /app

COPY calculator.py .
COPY test_calculator.py .

# Spustí testy při buildu – pokud testy selžou, build selže
RUN python -m unittest test_calculator.py -v

CMD ["python", "calculator.py"]