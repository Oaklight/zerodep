FROM python:3.14-slim

WORKDIR /app
COPY scripts/ scripts/
COPY lib/ lib/
COPY fonts/ fonts/
ENTRYPOINT ["python", "-I", "scripts/generate-font-manifest.py"]
