"""
AI Service for BFHL API - Uses Google Gemini API (lazy import)

This module avoids importing google.generativeai at import-time because
the package can trigger protobuf/native compatibility errors on some
Python setups. The import and client initialization are performed inside
`get_answer` so the app can run without Gemini when AI is not used.
"""

import os


class AIService:
    """Service for AI-powered single-word answers using Google Gemini."""

    def __init__(self):
        # Do not import or configure the Gemini client here.
        self._api_key = os.getenv('GEMINI_API_KEY')
        self._client = None

    def _ensure_client(self):
        """Lazily import and configure the Gemini client.

        Raises a descriptive Exception if the library or environment is
        improperly configured.
        """
        if self._client is not None:
            return

        if not self._api_key:
            raise ValueError('GEMINI_API_KEY environment variable not set')

        try:
            # Force protobuf to use the pure-Python implementation which
            # avoids native extension/metaclass issues on some Python builds.
            import os as _os
            _os.environ.setdefault('PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION', 'python')
            import google.generativeai as genai
        except Exception as e:
            raise ImportError(f'Unable to import google.generativeai: {e}')

        try:
            genai.configure(api_key=self._api_key)
            # Create model handle; use available model (gemini-pro deprecated)
            try:
                # Try newer models first
                self._client = genai.GenerativeModel('gemini-1.5-flash')
            except Exception:
                try:
                    # Fallback to other available model
                    self._client = genai.GenerativeModel('gemini-1.5-pro')
                except Exception:
                    # Fallback to older model if available
                    self._client = genai.GenerativeModel('gemini-pro')
        except Exception as e:
            raise Exception(f'Error initializing Gemini client: {e}')

    def get_answer(self, question: str) -> str:
        """Get a single-word answer for a question using Google Gemini.

        This will import and initialize the Gemini client on first use.
        """
        self._ensure_client()

        try:
            prompt = (
                "Answer the following question with exactly ONE word only."
                " Do not explain, do not add punctuation, just the single word.\n\n"
                f"Question: {question}\n\nAnswer:"
            )

            # The library may expose different call signatures; handle common cases.
            if hasattr(self._client, 'generate_content'):
                resp = self._client.generate_content(prompt)
                answer = getattr(resp, 'text', str(resp)).strip()
            else:
                # Fallback: try calling generate or predict-like methods
                resp = self._client.generate(prompt)
                answer = getattr(resp, 'text', str(resp)).strip()

            words = answer.split()
            if words:
                return words[0].strip('.,!?;:')

            return answer

        except Exception as e:
            raise Exception(f'Error calling Gemini API: {e}')
