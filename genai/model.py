
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"


def generate_response(prompt: str, response_format=None, num_predict=None) -> str:

    if not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.3,
            "num_ctx": 4096
        }
    }

    # Enable JSON mode only when requested.
    if response_format:
        payload["format"] = response_format

    # Limit output length when requested.
    if num_predict:
        payload["options"]["num_predict"] = num_predict

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=300
        )

        response.raise_for_status()

        result = response.json()

        return result.get("response", "").strip()

    except requests.exceptions.ConnectionError:
        raise RuntimeError(
            "Cannot connect to Ollama. Make sure Ollama is running."
        )

    except requests.exceptions.Timeout:
        raise RuntimeError("AI generation timed out.")

    except requests.exceptions.RequestException as error:
        raise RuntimeError(f"Ollama API error: {error}")
