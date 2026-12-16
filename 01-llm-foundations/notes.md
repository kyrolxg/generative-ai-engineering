# LLM Foundations

## Training vs Inference

- Training updates model weights using training data.
- Inference uses a trained model to generate predictions.
- Calling the Gemini API performs remote inference.

## LLM API Components

- API key: Authentication credential.
- Client: Interface for communicating with the provider.
- Model: Performs inference.
- Prompt: Input to the model.
- Response: Generated content and associated metadata.

## Gemini SDK

- genai.Client(): Initializes the API client.
- client.models.generate_content(): Generates content.
- response.text: Extracts generated text.
- response.usage_metadata: Contains token usage statistics.

## Token Usage

- prompt_token_count: Input tokens.
- candidates_token_count: Generated response tokens.
- total_token_count: Provider-reported total tokens.

Always prefer the provider's total token count instead
of manually adding input and output tokens.

## Latency

Use time.perf_counter() before and after an API request.

Latency = End time - Start time

End-to-end latency includes network communication,
server processing, generation and any retries.

## API Errors

- 400: Invalid request.
- 401: Authentication required.
- 403: Insufficient permissions.
- 404: Resource or model not found.
- 429: Rate limit or quota exceeded.
- 500: Internal server error.
- 503: Service unavailable.

## Engineering Principles

- Never hardcode API keys.
- Keep secrets in environment variables.
- Validate configuration early (fail fast).
- Inspect API response objects.
- Measure token consumption and latency.
- Do not assume external APIs are always available.

## Practical Experiment

Successfully implemented a Gemini CLI application.

Observed results:
- Input tokens: 12
- Output tokens: 40
- Request latency: 10.29 seconds

## Debugging Experience

- Fixed incorrect positional argument usage.
- Encountered HTTP 503 due to high model demand.
- Switched to a lightweight model successfully.

## Implementation Reference

See main.py.
