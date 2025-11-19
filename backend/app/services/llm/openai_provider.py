"""OpenAI LLM provider"""
from typing import Dict, Any, Iterator
import openai

from app.core.config import settings
from app.services.llm.base import LLMProvider, LLMResponse


class OpenAIProvider(LLMProvider):
    """OpenAI LLM provider implementation"""

    def __init__(self):
        self.client = openai.OpenAI(api_key=settings.OPENAI_API_KEY)

    def generate(self, prompt: str, config: Dict[str, Any]) -> LLMResponse:
        """Generate text using OpenAI API"""
        try:
            response = self.client.chat.completions.create(
                model=config.get('llm_model', 'gpt-4'),
                messages=[
                    {"role": "system", "content": "You are a SQL expert assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=config.get('temperature', 0.0),
                max_tokens=config.get('max_tokens', 500),
            )

            text = response.choices[0].message.content
            token_count = response.usage.total_tokens if response.usage else 0

            return LLMResponse(text=text, token_count=token_count)

        except Exception as e:
            raise Exception(f"OpenAI API error: {str(e)}")

    def stream(self, prompt: str, config: Dict[str, Any]) -> Iterator[str]:
        """Stream text generation using OpenAI API"""
        try:
            stream = self.client.chat.completions.create(
                model=config.get('llm_model', 'gpt-4'),
                messages=[
                    {"role": "system", "content": "You are a SQL expert assistant."},
                    {"role": "user", "content": prompt}
                ],
                temperature=config.get('temperature', 0.0),
                max_tokens=config.get('max_tokens', 500),
                stream=True
            )

            for chunk in stream:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content

        except Exception as e:
            raise Exception(f"OpenAI API error: {str(e)}")
