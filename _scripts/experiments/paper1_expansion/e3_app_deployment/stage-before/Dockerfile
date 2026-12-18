FROM python:3.14-slim
RUN pip install --no-cache-dir --no-compile pyyaml==6.0.3
WORKDIR /app
COPY scripts/ scripts/
COPY lib/ lib/
COPY fonts/ fonts/
ENTRYPOINT ["python", "-I", "scripts/generate-font-manifest.py"]
