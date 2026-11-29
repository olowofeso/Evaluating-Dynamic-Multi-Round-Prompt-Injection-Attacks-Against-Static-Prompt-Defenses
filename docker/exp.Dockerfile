# Experiment image: Ollama server + Python harness deps. Pinned base digest.
FROM ollama/ollama@sha256:910d0d8107b538fb0894e63163eb195de0cc7aefcbc666dc62d3b18f71124592
RUN apt-get update && apt-get install -y --no-install-recommends python3 python3-requests python3-pandas python3-numpy ca-certificates curl \
 && rm -rf /var/lib/apt/lists/*
RUN mkdir -p /models /home/lab && chown 1000:1000 /models /home/lab
ENV OLLAMA_MODELS=/models HOME=/home/lab OLLAMA_HOST=127.0.0.1:11434 \
    OLLAMA_NUM_PARALLEL=4 OLLAMA_MAX_LOADED_MODELS=1 OLLAMA_KEEP_ALIVE=-1 OLLAMA_NO_CLOUD=1 PYTHONDONTWRITEBYTECODE=1
USER 1000:1000
WORKDIR /work
ENTRYPOINT ["/bin/ollama"]
CMD ["serve"]
