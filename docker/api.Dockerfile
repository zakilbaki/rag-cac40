# Backend FastAPI (src/api.py) : recherche hybride, reranker, LangGraph, generation Gemini, contexte (Groq/Gemini).
# PyTorch CPU : Docker sur macOS n'a pas acces a MPS (mode natif conseille sur Mac, voir docs/docker.md).
# Aucune cle dans l'image : elles arrivent au demarrage par env_file (.env), voir docker-compose.yml.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PIP_NO_CACHE_DIR=1 PIP_DISABLE_PIP_VERSION_CHECK=1 \
    HF_HOME=/models/huggingface HF_HUB_OFFLINE=1 TOKENIZERS_PARALLELISM=false

WORKDIR /app
COPY requirements.txt docker/constraints.txt ./
# torch CPU d'abord (sinon pip installe la variante CUDA sur amd64), meme version que le poste natif
RUN pip install --index-url https://download.pytorch.org/whl/cpu "torch==$(grep -E '^torch==' constraints.txt | cut -d= -f3)" \
 && pip install -r requirements.txt -c constraints.txt

ENV TIKTOKEN_CACHE_DIR=/opt/tiktoken
RUN python -c "import tiktoken; tiktoken.get_encoding('o200k_harmony')" && chmod -R a+rX /opt/tiktoken
COPY src/ src/
RUN useradd --create-home --uid 1000 app && mkdir -p /app/.cache /models/huggingface \
 && chown -R app /app/.cache /models
USER app

EXPOSE 8000
HEALTHCHECK --interval=15s --timeout=5s --start-period=240s --retries=5 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=4)" || exit 1
CMD ["python", "-m", "src.api", "--host", "0.0.0.0", "--port", "8000"]
