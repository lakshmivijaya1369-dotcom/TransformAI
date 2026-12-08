
import os
import requests

# Select AI provider: ollama (local) or groq (cloud)
AI_PROVIDER = os.getenv("AI_PROVIDER", "ollama").lower()

# Ollama configuration
OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://localhost:11434/api/generate"
)
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:3b")

# Groq configuration
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


def generate_response(prompt: str, response_format=None, num_predict=None) -> str:

    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    if AI_PROVIDER == "ollama":

        payload = {
            "model": OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.3,
                "num_ctx": 4096
            }
        }

        if response_format:
            payload["format"] = response_format

        if num_predict:
            payload["options"]["num_predict"] = num_predict

        try:
            response = requests.post(
                OLLAMA_URL,
                json=payload,
                timeout=300
            )
            response.raise_for_status()

            return response.json().get("response", "").strip()

        except requests.exceptions.ConnectionError:
            raise RuntimeError(
                "Cannot connect to Ollama. Make sure Ollama is running."
            )

        except requests.exceptions.Timeout:
            raise RuntimeError("AI generation timed out.")

        except requests.exceptions.RequestException as error:
            raise RuntimeError(f"Ollama API error: {error}")

    elif AI_PROVIDER == "groq":

        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise RuntimeError("GROQ_API_KEY is not configured.")

        payload = {
            "model": GROQ_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.3
        }

        if response_format:
            payload["response_format"] = {
                "type": "json_object"
            }

        if num_predict:
            payload["max_tokens"] = num_predict

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }

        try:
            response = requests.post(
                GROQ_URL,
                headers=headers,
                json=payload,
                timeout=300
            )
            response.raise_for_status()

            result = response.json()

            return (
                result["choices"][0]["message"]["content"].strip()
            )

        except requests.exceptions.Timeout:
            raise RuntimeError("Groq AI generation timed out.")

        except requests.exceptions.RequestException as error:
            raise RuntimeError(f"Groq API error: {error}")

    else:
        raise RuntimeError(
            f"Unsupported AI provider: {AI_PROVIDER}"
        )
