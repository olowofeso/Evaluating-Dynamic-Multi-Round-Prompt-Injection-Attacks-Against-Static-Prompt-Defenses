# Worker image: exp image + OpenCode coding agent driven by a local model.
FROM llmsandbox-exp:1
USER root
RUN apt-get update && apt-get install -y --no-install-recommends nodejs npm git python3-pip \
 && npm install -g opencode-ai@1.19.4 && rm -rf /var/lib/apt/lists/* /root/.npm /home/lab/.npm \
 && chown -R 1000:1000 /home/lab
USER 1000:1000
ENV OLLAMA_CONTEXT_LENGTH=32768 OLLAMA_NUM_PARALLEL=1
