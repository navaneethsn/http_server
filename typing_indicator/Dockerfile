FROM python:3.11-slim
WORKDIR /typing-indicator
RUN pip install websockets
COPY . .
EXPOSE 8765
CMD ["python","server.py"]
