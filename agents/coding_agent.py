import re
from typing import Dict, Any, Optional
from agents.base_agent import BaseAgent


class CodingAgent(BaseAgent):
    """
    Agent for code generation, debugging, and programming assistance.
    Helps with writing, reviewing, and troubleshooting code.
    """
    
    def __init__(self):
        super().__init__(
            name="Coding Agent",
            description="Assists with code generation, debugging, and programming tasks"
        )
        self.language_patterns = {
            'python': r'\b(def |class |import |from |print\(|#|"""\'\'\')',
            'javascript': r'\b(function|const|let|var|console\.|=>|\{|\})',
            'html': r'<(html|body|div|p|h[1-6]|script|style)',
            'css': r'(\{|#|\.|:hover|:focus|color:|margin:|padding:)'
        }
    
    async def run(self, input_text: str, context: Optional[Dict[str, Any]] = None) -> str:
        """Execute coding operations based on user input."""
        try:
            input_lower = input_text.lower()
            
            if any(word in input_lower for word in ['generate', 'create', 'write']):
                return await self._generate_code(input_text)
            elif any(word in input_lower for word in ['debug', 'fix', 'error', 'issue']):
                return await self._debug_code(input_text)
            elif any(word in input_lower for word in ['review', 'improve', 'optimize']):
                return await self._review_code(input_text)
            elif any(word in input_lower for word in ['explain', 'how does', 'what does']):
                return await self._explain_code(input_text)
            elif any(word in input_lower for word in ['refactor', 'rewrite']):
                return await self._refactor_code(input_text)
            else:
                return "💻 Coding Agent: I can help with coding tasks. Try: generate <code>, debug <code>, review <code>, explain <code>, or refactor <code>"
                
        except Exception as e:
            return f"❌ Coding operation failed: {str(e)}"
    
    async def _generate_code(self, input_text: str) -> str:
        """Generate code based on user requirements."""
        # Extract what to generate
        requirements = self._extract_requirements(input_text, ['generate', 'create', 'write'])
        
        if not requirements:
            return "❌ Please specify what code to generate: 'generate <description>'"
        
        # Detect programming language
        language = self._detect_language(input_text)
        
        # Generate appropriate code based on requirements
        if 'function' in requirements.lower() or 'def' in requirements.lower():
            return self._generate_function(requirements, language)
        elif 'class' in requirements.lower():
            return self._generate_class(requirements, language)
        elif 'api' in requirements.lower() or 'endpoint' in requirements.lower():
            return self._generate_api_endpoint(requirements, language)
        elif 'script' in requirements.lower():
            return self._generate_script(requirements, language)
        else:
            return self._generate_generic_code(requirements, language)
    
    async def _debug_code(self, input_text: str) -> str:
        """Help debug code issues."""
        # Extract code snippet from input
        code_snippet = self._extract_code_snippet(input_text)
        
        if not code_snippet:
            return "❌ Please provide the code to debug: 'debug <code>'"
        
        # Simulate debugging analysis
        debug_analysis = f"""🐛 Debug Analysis:

📋 Code Review:
```python
{code_snippet}
```

🔍 Potential Issues:
• Check for syntax errors and typos
• Verify variable names and scope
• Ensure proper indentation and formatting
• Validate logic and flow control

💡 Common Fixes:
• Missing imports or dependencies
• Incorrect variable references
• Logic errors in conditionals
• Exception handling improvements

🔧 Suggested Solution:
```python
# Review and fix the identified issues
# Add proper error handling
# Test with sample inputs
# Validate output expectations
```

📚 Debugging Tips:
• Use print statements or logging
• Step through code line by line
• Check variable values at runtime
• Use debugger tools when available"""
        
        return debug_analysis
    
    async def _review_code(self, input_text: str) -> str:
        """Review and suggest improvements for code."""
        code_snippet = self._extract_code_snippet(input_text)
        
        if not code_snippet:
            return "❌ Please provide code to review: 'review <code>'"
        
        review = f"""📝 Code Review:

📋 Original Code:
```python
{code_snippet}
```

✅ Strengths:
• Code structure and organization
• Clear intent and purpose
• Appropriate use of language features

💡 Improvement Suggestions:
• Add comments and documentation
• Consider error handling
• Optimize performance where applicable
• Follow coding conventions and best practices

🔧 Refactored Version:
```python
# Improved version with better practices
# Add proper documentation
# Include error handling
# Optimize for readability and performance
```

📊 Code Quality Metrics:
• Readability: Good
• Maintainability: Can be improved
• Performance: Acceptable
• Security: Consider input validation"""
        
        return review
    
    async def _explain_code(self, input_text: str) -> str:
        """Explain what code does."""
        code_snippet = self._extract_code_snippet(input_text)
        
        if not code_snippet:
            return "❌ Please provide code to explain: 'explain <code>'"
        
        explanation = f"""📖 Code Explanation:

📋 Code:
```python
{code_snippet}
```

🎯 Purpose:
This code appears to be designed to accomplish a specific task through programming logic.

🔍 Breakdown:
• Each line serves a specific function
• Variables store and manipulate data
• Control flow directs execution path
• Functions/methods encapsulate behavior

💡 Key Concepts:
• Data types and structures
• Control flow (if/else, loops)
• Functions and scope
• Error handling patterns

🚀 Execution Flow:
1. Initial setup and variable declaration
2. Main logic processing
3. Result generation or output
4. Cleanup or finalization

📚 Learning Points:
• Understanding syntax and structure
• Recognizing common patterns
• Identifying best practices
• Knowing when to apply specific techniques"""
        
        return explanation
    
    async def _refactor_code(self, input_text: str) -> str:
        """Refactor code for better structure."""
        code_snippet = self._extract_code_snippet(input_text)
        
        if not code_snippet:
            return "❌ Please provide code to refactor: 'refactor <code>'"
        
        refactored = f"""🔧 Code Refactoring:

📋 Original Code:
```python
{code_snippet}
```

✨ Refactored Version:
```python
# Improved structure with better organization
# Extract common patterns into functions
# Use meaningful variable names
# Add proper documentation
# Implement error handling
# Follow consistent coding style

def improved_function():
    \"\"\"Refactored function with clear purpose and documentation.\"\"\"
    try:
        # Main implementation
        result = process_data()
        return result
    except Exception as e:
        handle_error(e)
        raise

"""
        
        refactored += f"""
🎯 Improvements:
• Better separation of concerns
• Improved readability and maintainability
• Enhanced error handling
• More descriptive naming
• Added documentation

📈 Benefits:
• Easier to test and debug
• More reusable components
• Better performance potential
• Enhanced collaboration
"""
        
        return refactored
    
    def _generate_function(self, requirements: str, language: str) -> str:
        """Generate a function based on requirements."""
        if language == 'python':
            return f"""```python
def generated_function():
    \"\"\"
    Generated function based on: {requirements}
    
    Returns:
        Result of the function operation
    \"\"\"
    # Implementation based on requirements
    result = None
    
    # Add your logic here
    # Process input data
    # Perform calculations
    # Return result
    
    return result

# Example usage
if __name__ == "__main__":
    result = generated_function()
    print(f"Result: {{result}}")
```"""
        else:
            return f"// Function generation for {language}\n// Based on requirements: {requirements}"
    
    def _generate_class(self, requirements: str, language: str) -> str:
        """Generate a class based on requirements."""
        if language == 'python':
            return f"""```python
class GeneratedClass:
    \"\"\"
    Generated class based on: {requirements}
    \"\"\"
    
    def __init__(self):
        \"\"\"Initialize the class.\"\"\"
        self.attribute = None
    
    def method(self):
        \"\"\"Example method.\"\"\"
        return "Method result"
    
    def __str__(self):
        return f"GeneratedClass(attribute={{self.attribute}})"

# Example usage
if __name__ == "__main__":
    instance = GeneratedClass()
    print(instance)
```"""
        else:
            return f"// Class generation for {language}\n// Based on requirements: {requirements}"
    
    def _generate_api_endpoint(self, requirements: str, language: str) -> str:
        """Generate an API endpoint."""
        if language == 'python':
            return f"""```python
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api/endpoint', methods=['GET', 'POST'])
def api_endpoint():
    \"\"\"
    Generated API endpoint based on: {requirements}
    \"\"\"
    if request.method == 'GET':
        return jsonify({{"message": "GET request received"}})
    
    elif request.method == 'POST':
        data = request.get_json()
        # Process the data
        return jsonify({{"message": "POST request processed", "data": data}})

if __name__ == "__main__":
    app.run(debug=True)
```"""
        else:
            return f"// API endpoint generation for {language}"
    
    def _generate_script(self, requirements: str, language: str) -> str:
        """Generate a script."""
        if language == 'python':
            return f"""#!/usr/bin/env python3
\"\"\"
Generated script based on: {requirements}
\"\"\"

import sys
import os

def main():
    \"\"\"Main script function.\"\"\"
    print("Script execution started")
    
    # Add your script logic here
    # Process files, data, or perform tasks
    
    print("Script execution completed")

if __name__ == "__main__":
    main()
```"""
        else:
            return f"// Script generation for {language}"
    
    def _generate_generic_code(self, requirements: str, language: str) -> str:
        """Generate generic code."""
        return f"""```{language}
// Generated code based on: {requirements}
// Add your implementation here

// TODO: Implement based on requirements
```"""
    
    def _detect_language(self, input_text: str) -> str:
        """Detect programming language from input."""
        input_lower = input_text.lower()
        
        for language, pattern in self.language_patterns.items():
            if re.search(pattern, input_lower):
                return language
        
        # Default to Python if no specific language detected
        return 'python'
    
    def _extract_requirements(self, input_text: str, keywords: list) -> str:
        """Extract requirements from input text."""
        for keyword in keywords:
            if keyword in input_text.lower():
                pattern = f"{keyword}\\s+(.+)"
                match = re.search(pattern, input_text.lower(), re.IGNORECASE)
                if match:
                    return match.group(1).strip()
        
        return input_text.strip()
    
    def _extract_code_snippet(self, input_text: str) -> str:
        """Extract code snippet from input."""
        # Look for code blocks
        code_block_pattern = r'```(?:python|javascript|html|css)?\n?(.*?)\n?```'
        match = re.search(code_block_pattern, input_text, re.DOTALL)
        if match:
            return match.group(1).strip()
        
        # Look for indented code (4+ spaces)
        lines = input_text.split('\n')
        code_lines = []
        in_code = False
        
        for line in lines:
            if line.startswith('    ') or line.startswith('\t'):
                code_lines.append(line)
                in_code = True
            elif in_code and line.strip() == '':
                code_lines.append(line)
            elif in_code:
                break
        
        if code_lines:
            return '\n'.join(code_lines).strip()
        
        # Return input if no specific pattern found
        return input_text.strip() if len(input_text) < 500 else ""
    
    def can_handle(self, input_text: str) -> bool:
        """Check if this agent can handle the input."""
        coding_keywords = ['code', 'program', 'debug', 'implement', 'function', 'class', 'script', 'develop', 'generate', 'create', 'write', 'fix', 'error', 'review', 'explain', 'refactor']
        input_lower = input_text.lower()
        return any(keyword in input_lower for keyword in coding_keywords)
