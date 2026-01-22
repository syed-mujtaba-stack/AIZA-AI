from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class BaseAgent(ABC):
    """
    Base class for all AI agents.
    Each agent must implement the run method with a consistent interface.
    """
    
    def __init__(self, name: str, description: str):
        self.name = name
        self.description = description
    
    @abstractmethod
    async def run(self, input_text: str, context: Optional[Dict[str, Any]] = None) -> str:
        """
        Execute the agent's primary function.
        
        Args:
            input_text: The user's input/request
            context: Optional context information
            
        Returns:
            str: The agent's response
        """
        pass
    
    def can_handle(self, input_text: str) -> bool:
        """
        Check if this agent can handle the given input.
        Override in subclasses for custom routing logic.
        
        Args:
            input_text: The user's input
            
        Returns:
            bool: True if this agent can handle the input
        """
        return False
    
    def __str__(self) -> str:
        return f"{self.name}: {self.description}"
