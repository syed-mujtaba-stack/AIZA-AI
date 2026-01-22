"""
Agents package for the modular chatbot system.

This package contains specialized AI agents that can handle specific types of tasks:
- FileAgent: File and folder operations
- ResearchAgent: Research and information gathering
- CodingAgent: Code generation and debugging
- PlannerAgent: Task planning and organization

Each agent inherits from BaseAgent and implements a consistent interface.
"""

from .base_agent import BaseAgent
from .file_agent import FileAgent
from .research_agent import ResearchAgent
from .coding_agent import CodingAgent
from .planner_agent import PlannerAgent

__all__ = [
    'BaseAgent',
    'FileAgent', 
    'ResearchAgent',
    'CodingAgent',
    'PlannerAgent'
]
