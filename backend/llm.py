import os
import anthropic
from dotenv import load_dotenv
import pydantic

load_dotenv()

# --- Configuration ---
if os.getenv("ANTHROPIC_API_KEY") is None:
    raise RuntimeError("ANTHROPIC_API_KEY was not found. Add it to your .env file.")

MODEL = os.getenv("ANTHROPIC_MODEL", "claude-haiku-5-5")
MAX_TOKENS = 1024
TIMEOUT_SECONDS = 30.0

# One client, created once and reused by every call
client = anthropic.Anthropic(timeout=TIMEOUT_SECONDS)

def call_llm(system_prompt, user_message):
    """Send one message to Claude and return the response.

    Input: system prompt (instructions), user message (request), temperature
    Output: the model's reply as a plain string
    Raises: RuntimeError with a readable message if call fails
    """
    try:
        response = client.messages.create(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            system=system_prompt,
            messages=[{"role": "user", "content": user_message}]
        )
    except anthropic.AuthenticationError as e:
        raise RuntimeError("Authenication failed: check ANTHROPIC_API_KEY in .env") from e
    except anthropic.RateLimitError as e:
        raise RuntimeError("Rate limited: wait and try again") from e
    except anthropic.APITimeoutError as e:
        raise RuntimeError(f"No reply within {TIMEOUT_SECONDS} seconds") from e
    except anthropic.APIConnectionError as e:
        raise RuntimeError("Could not reach API: check your internet connection") from e
    except anthropic.APIStatusError as e:
        raise RuntimeError(f"API error {e.status_code}: {e.message}") from e

    print(
        f" [llm] model={response.model}"
        f"in={response.usage.input_tokens} out={response.usage.output_tokens}"
        f"stop={response.stop_reason}"
    )

    return "".join(block.text for block in response.content if block.type == "text")

def call_llm_structured(system_prompt, user_message, output_model):
    """Send one message to Claude and return the structured response
        accordiing to created Pydantic response structure.
    
        Input: system prompt (instructions), user message (request), output model
        Output: the model's structured reply
        Raises: RuntimeError with a readable message if call fails
        """
    try:
        response = client.messages.parse(
            model=MODEL,
            max_tokens=MAX_TOKENS,
            system=system_prompt,
            messages=[{"role": "user", "content": user_message}],
            output_format=output_model,
        )

    except anthropic.AuthenticationError as e:
        raise RuntimeError("Authenication failed: check ANTHROPIC_API_KEY in .env") from e
    except anthropic.RateLimitError as e:
        raise RuntimeError("Rate limited: wait and try again") from e
    except anthropic.APITimeoutError as e:
        raise RuntimeError(f"No reply within {TIMEOUT_SECONDS} seconds") from e
    except anthropic.APIConnectionError as e:
        raise RuntimeError("Could not reach API: check your internet connection") from e
    except anthropic.APIStatusError as e:
        raise RuntimeError(f"API error {e.status_code}: {e.message}") from e
    except pydantic.ValidationError as e:
        raise RuntimeError(f"Model reply failed validation: {e}") from e

    print(
            f" [llm] model={response.model} in={response.usage.input_tokens} out={response.usage.output_tokens}"
            f"stop={response.stop_reason}"
        )

    if response.parsed_output is None:
        if response.stop_reason == "max_tokens":
                    MAX_TOKENS *= 2
        raise RuntimeError(f"Runtime Error: {response.stop_reason}")
    
    return response.parsed_output


if __name__ == "__main__":
    reply = call_llm("You are a helpful assistant.", "Reply with one word: hello")
    print("Reply:", reply)


