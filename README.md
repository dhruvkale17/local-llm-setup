# Optimized Local LLM & Inference Infrastructure

A production-ready local AI stack optimized for mid-range consumer hardware (NVIDIA GTX 1660 Ti), featuring secure remote access and multi-modal capabilities.

## Technical Highlights
- **Engineered** a high-performance local inference server using **Ollama** and **Docker**, optimizing **GGUF quantization** to run 7B-14B parameter models efficiently on 6GB VRAM.
- **Benchmarking(To Do)** various architectures (MoE, Dense, SLMs) using **Tokens Per Second (TPS)** and logic accuracy metrics to balance latency and reasoning quality.
- **Deployed** a secure, private **Multi-Modal/RAG** environment with **Open WebUI** and **Tailscale**, enabling encrypted remote access without third-party data exposure.

## Tech Stack
- **Inference Engine:** Ollama
- **Orchestration:** Docker Compose
- **Networking:** Tailscale (Mesh VPN)
- **Interface:** Open WebUI
- **Hardware:** NVIDIA GTX 1660 Ti (6GB VRAM)
