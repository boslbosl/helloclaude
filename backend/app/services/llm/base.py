"""Base LLM provider interface"""
from abc import ABC, abstractmethod
from typing import Dict, Any, Iterator


class LLMResponse:
    """LLM response container"""

    def __init__(self, text: str, token_count: int = 0):
        self.text = text
        self.token_count = token_count


class LLMProvider(ABC):
    """Abstract base class for LLM providers"""

    @abstractmethod
    def generate(self, prompt: str, config: Dict[str, Any]) -> LLMResponse:
        """
        Generate text from prompt

        Args:
            prompt: Input prompt
            config: LLM configuration (model, temperature, max_tokens, etc.)

        Returns:
            LLMResponse object
        """
        pass

    @abstractmethod
    def stream(self, prompt: str, config: Dict[str, Any]) -> Iterator[str]:
        """
        Stream text generation from prompt

        Args:
            prompt: Input prompt
            config: LLM configuration

        Yields:
            Text chunks
        """
        pass
