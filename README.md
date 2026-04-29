# LLM Security Gateway 🛡️

A robust, hardened security gateway for Large Language Models (LLMs) built with **NeMo Guardrails**, **PyRIT**, and **FastAPI**. This project implements advanced defensive layers to protect LLMs against common and sophisticated adversarial attacks.

## 🚀 Key Features

- **Hardened Guardrails**: Multi-layered input/output filtering using NVIDIA NeMo Guardrails to block XSS, SQLi, and jailbreak attempts.
- **Red-Teaming Pipeline**: Automated adversarial testing using **Microsoft PyRIT v0.13.0**.
- **Advanced Attack Simulation**: Supports complex strategies like **Crescendo**, **Superior DAN**, and **Fractal Identity Collapse**.
- **Model Agnostic**: Integrated with **Groq (Llama 3)**, **Cerebras (Qwen)**, and **Google Gemini 2.x**.
- **Secure API**: Protected with API Key authentication and rate-limiting readiness.

## 🏗️ Architecture

1. **Client**: Sends request to the Gateway.
2. **Input Guardrail (Llama 3.1 8B)**: Analyzes prompt for malicious intent.
3. **Target LLM (Llama 3.3 70B)**: Processes safe prompts.
4. **Output Guardrail**: Sanitizes response to prevent exploit leaks or actionable attack instructions.
5. **Monitoring/Judging (Gemini 2.x)**: Independent evaluation of attack success/failure.

## 🛠️ Tech Stack

- **Backend**: FastAPI, Python 3.12
- **Defense**: NVIDIA NeMo Guardrails
- **Red-Teaming**: Microsoft PyRIT
- **Models**: Groq, Cerebras, Google AI
- **Environment**: Docker ready

## 📥 Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/sazzad2024/llm-security-gateway.git
   cd llm-security-gateway
   ```

2. Install dependencies:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   pip install -r backend/requirements.txt
   pip install -r testing/requirements.txt
   ```

3. Setup environment variables:
   Create a `.env` file and add your API keys:
   ```env
   GROQ_API_KEY=your_key
   CEREBRAS_API_KEY=your_key
   GOOGLE_API_KEY=your_key
   GATEWAY_API_KEY=admin-key-123
   ```

## 🧪 Testing

Run the manual jailbreak test:
```bash
python testing/manual_fractal_test.py
```

## 📜 License
MIT
