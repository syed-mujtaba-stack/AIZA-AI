from typing import List, Optional, Dict, Any
import re
from agents.base_agent import BaseAgent


class AgentRouter:
    """
    Lightweight router for directing user requests to appropriate agents.
    """
    
    def __init__(self):
        self.agents: List[BaseAgent] = []
        self._keyword_mappings = {
            'file': ['file', 'folder', 'directory', 'read', 'write', 'create', 'delete', 'list', 'save'],
            'research': ['research', 'search', 'find', 'lookup', 'investigate', 'explore', 'web', 'internet'],
            'coding': ['code', 'program', 'debug', 'implement', 'function', 'class', 'script', 'develop'],
            'planner': ['plan', 'planning', 'organize', 'breakdown', 'steps', 'strategy', 'roadmap', 'schedule']
        }
    
    def register_agent(self, agent: BaseAgent, agent_type: str):
        """
        Register an agent with the router.
        
        Args:
            agent: The agent instance
            agent_type: Type identifier for routing (file, research, coding, planner)
        """
        self.agents.append(agent)
        setattr(self, f'{agent_type}_agent', agent)
    
    def detect_intent(self, input_text: str) -> Optional[str]:
        """
        Detect user intent based on keywords.
        
        Args:
            input_text: User's input
            
        Returns:
            str or None: Detected agent type
        """
        input_lower = input_text.lower()
        
        # Check for explicit agent mentions first
        for agent_type, keywords in self._keyword_mappings.items():
            if any(keyword in input_lower for keyword in keywords):
                return agent_type
        
        return None
    
    def route(self, input_text: str) -> Optional[BaseAgent]:
        """
        Route input to the appropriate agent.
        
        Args:
            input_text: User's input
            
        Returns:
            BaseAgent or None: Selected agent or None for normal chat
        """
        intent = self.detect_intent(input_text)
        
        if intent:
            agent = getattr(self, f'{intent}_agent', None)
            if agent:
                return agent
        
        # Check if any agent explicitly says it can handle this
        for agent in self.agents:
            if agent.can_handle(input_text):
                return agent
        
        return None
    
    def list_agents(self) -> List[str]:
        """
        Get list of available agents.
        
        Returns:
            List[str]: Agent descriptions
        """
        return [str(agent) for agent in self.agents]
