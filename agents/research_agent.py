import re
from typing import Dict, Any, Optional
from agents.base_agent import BaseAgent


class ResearchAgent(BaseAgent):
    """
    Agent for internet-style research and reasoning.
    Simulates web search and information gathering capabilities.
    """
    
    def __init__(self):
        super().__init__(
            name="Research Agent",
            description="Performs research, search, and information gathering tasks"
        )
        # Mock knowledge base for demonstration
        self.knowledge_base = {
            "python": "Python is a high-level, interpreted programming language known for its readability and versatility.",
            "machine learning": "Machine learning is a subset of AI that enables systems to learn and improve from experience without explicit programming.",
            "web development": "Web development involves creating websites and web applications using technologies like HTML, CSS, and JavaScript.",
            "api": "An API (Application Programming Interface) allows different software applications to communicate with each other.",
            "database": "A database is an organized collection of structured information, typically stored electronically in a computer system."
        }
    
    async def run(self, input_text: str, context: Optional[Dict[str, Any]] = None) -> str:
        """Execute research operations based on user input."""
        try:
            input_lower = input_text.lower()
            
            if any(word in input_lower for word in ['search', 'find', 'lookup']):
                return await self._search_information(input_text)
            elif any(word in input_lower for word in ['research', 'investigate', 'explore']):
                return await self._deep_research(input_text)
            elif any(word in input_lower for word in ['define', 'what is', 'explain']):
                return await self._define_term(input_text)
            elif any(word in input_lower for word in ['compare', 'difference', 'versus']):
                return await self._compare_topics(input_text)
            else:
                return "🔍 Research Agent: I can help with research tasks. Try: search <topic>, research <topic>, define <term>, or compare <topic1> vs <topic2>"
                
        except Exception as e:
            return f"❌ Research operation failed: {str(e)}"
    
    async def _search_information(self, input_text: str) -> str:
        """Perform a quick search for information."""
        # Extract search query
        query = self._extract_query(input_text, ['search', 'find', 'lookup'])
        
        if not query:
            return "❌ Please specify what to search for: 'search <topic>'"
        
        # Simulate search results
        results = []
        
        # Check knowledge base first
        for key, value in self.knowledge_base.items():
            if key.lower() in query.lower() or query.lower() in key.lower():
                results.append(f"📚 {key.title()}: {value}")
        
        # Add simulated web results
        if not results:
            results = [
                f"🔍 Found information about '{query}':",
                f"• {query} is a topic that can be researched further",
                f"• Consider checking official documentation or academic sources",
                f"• Related topics might include similar concepts in the same domain"
            ]
        
        return "\n".join(results)
    
    async def _deep_research(self, input_text: str) -> str:
        """Perform in-depth research on a topic."""
        query = self._extract_query(input_text, ['research', 'investigate', 'explore'])
        
        if not query:
            return "❌ Please specify what to research: 'research <topic>'"
        
        # Simulate comprehensive research
        research_result = f"""📖 Deep Research: {query}

🔍 Overview:
{query} is a subject that warrants comprehensive investigation.

📊 Key Findings:
• Primary aspects and characteristics of {query}
• Historical context and development
• Current applications and relevance
• Future prospects and trends

🎯 Research Areas:
• Technical specifications and details
• Practical implementations and use cases
• Comparative analysis with alternatives
• Expert opinions and case studies

💡 Recommendations:
• Consult primary sources for authoritative information
• Review recent publications and studies
• Consider multiple perspectives for balanced understanding
• Verify information through cross-referencing

📚 Further Reading:
• Academic journals and research papers
• Industry reports and whitepapers
• Official documentation and standards
• Expert interviews and analyses"""
        
        return research_result
    
    async def _define_term(self, input_text: str) -> str:
        """Define a term or concept."""
        query = self._extract_query(input_text, ['define', 'what is', 'explain'])
        
        if not query:
            return "❌ Please specify what to define: 'define <term>' or 'what is <term>'"
        
        # Check knowledge base
        for key, value in self.knowledge_base.items():
            if key.lower() in query.lower():
                return f"📝 Definition: {key.title()}\n\n{value}"
        
        # Generate generic definition
        definition = f"""📝 Definition: {query}

{query} refers to a concept, technology, or topic that can be defined within its specific context.

🔍 Key Aspects:
• Core characteristics and properties
• Typical applications and uses
• Relationship to similar concepts
• Importance in its field

💡 Note: For precise definitions, consult domain-specific documentation or authoritative sources."""
        
        return definition
    
    async def _compare_topics(self, input_text: str) -> str:
        """Compare two or more topics."""
        # Extract comparison topics
        parts = input_text.lower().split(' vs ')
        if len(parts) < 2:
            # Try other comparison patterns
            if 'compare' in input_text.lower():
                parts = input_text.lower().replace('compare ', '').split(' and ')
            if len(parts) < 2:
                return "❌ Please specify topics to compare: 'compare <topic1> vs <topic2>'"
        
        topic1 = parts[0].strip()
        topic2 = parts[1].strip()
        
        comparison = f"""⚖️ Comparison: {topic1.title()} vs {topic2.title()}

📊 Similarities:
• Both are subjects within their respective domains
• Each has unique characteristics and applications
• Both contribute to their field of study

🔍 Differences:
{topic1.title()}:
• Specific characteristics and features of {topic1}
• Typical use cases and applications
• Strengths and advantages

{topic2.title()}:
• Specific characteristics and features of {topic2}
• Typical use cases and applications
• Strengths and advantages

🎯 Use Cases:
• Choose {topic1} when: specific scenarios favor {topic1}
• Choose {topic2} when: specific scenarios favor {topic2}

💡 Consider factors like:
• Requirements and constraints
• Available resources and expertise
• Long-term maintenance and scalability"""
        
        return comparison
    
    def _extract_query(self, input_text: str, keywords: list) -> str:
        """Extract the main query from input text."""
        for keyword in keywords:
            if keyword in input_text.lower():
                # Extract text after the keyword
                pattern = f"{keyword}\\s+(.+)"
                match = re.search(pattern, input_text.lower(), re.IGNORECASE)
                if match:
                    return match.group(1).strip()
        
        # If no keyword match, return the whole input (cleaned)
        return input_text.strip()
    
    def can_handle(self, input_text: str) -> bool:
        """Check if this agent can handle the input."""
        research_keywords = ['research', 'search', 'find', 'lookup', 'investigate', 'explore', 'web', 'internet', 'define', 'what is', 'explain', 'compare', 'difference', 'versus']
        input_lower = input_text.lower()
        return any(keyword in input_lower for keyword in research_keywords)
