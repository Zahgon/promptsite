import json
import time
from functools import wraps
from typing import Any, Callable, Dict, List, Optional

from .config import Config
from .core import PromptSite
from .exceptions import ContentRequiredError, PromptNotFoundError


def tracker(
    prompt_id: str,
    content: Optional[str] = None,
    description: Optional[str] = None,
    tags: Optional[List[str]] = None,
    ps_config: Optional[Dict] = None,
    ps: Optional[PromptSite] = None,
    llm_config: Optional[Dict] = None,
    variables: Optional[Dict] = None,
    disable_tracking: bool = False,
) -> Callable:
    """
    Decorator to automatically register prompts and track their executions.

    Args:
        prompt_id: Unique identifier for the prompt
        content: Optional content for the prompt
        description: Optional description of the prompt
        tags: Optional list of tags
        ps_config: Optional configuration dictionary for PromptSite
        ps: Optional PromptSite instance (will create new one if not provided)
        llm_config: Optional configuration dictionary for the LLM
        disable_tracking: Optional boolean to disable tracking of versions and runs
    """

    def decorator(func: Callable) -> Callable:
        @wraps(func)
        pass

    return decorator
