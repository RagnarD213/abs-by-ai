# Gemini API and manual Antigravity handoffs

The shared `gemini.sh` subscription wrapper was retired on November 29, 2026. The old entry point exits with instructions. See the standing rule in [AGENTS.md](../../../../AGENTS.md).

For programmatic Gemini requests, use a paid Google AI Studio key via `GEMINI_API_KEY` or use Vertex AI. The [client video delivery check](../../client-vsl/tools/delivery_gemini.py) is an existing example of a direct API-key integration for video review.

For work that needs Antigravity, prepare a handoff with the project folder, exact input paths, requested output, and a prompt Dan can paste into the official app. Dan opens the app and starts the task himself. For example:

> Open the project folder and read the handoff at [path]. Complete the requested work using the listed inputs, then report the output paths and verification results.
