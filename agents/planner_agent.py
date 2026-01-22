import re
from typing import Dict, Any, Optional, List
from agents.base_agent import BaseAgent


class PlannerAgent(BaseAgent):
    """
    Agent for task planning and breakdown.
    Helps organize complex tasks into manageable steps.
    """
    
    def __init__(self):
        super().__init__(
            name="Planner Agent",
            description="Assists with task planning, organization, and breakdown into steps"
        )
    
    async def run(self, input_text: str, context: Optional[Dict[str, Any]] = None) -> str:
        """Execute planning operations based on user input."""
        try:
            input_lower = input_text.lower()
            
            if any(word in input_lower for word in ['plan', 'planning']):
                return await self._create_plan(input_text)
            elif any(word in input_lower for word in ['organize', 'structure']):
                return await self._organize_task(input_text)
            elif any(word in input_lower for word in ['breakdown', 'steps', 'break down']):
                return await self._breakdown_task(input_text)
            elif any(word in input_lower for word in ['roadmap', 'timeline', 'schedule']):
                return await self._create_roadmap(input_text)
            elif any(word in input_lower for word in ['strategy', 'approach']):
                return await self._develop_strategy(input_text)
            else:
                return "📋 Planner Agent: I can help with planning tasks. Try: plan <task>, organize <project>, breakdown <task>, create roadmap <project>, or develop strategy <goal>"
                
        except Exception as e:
            return f"❌ Planning operation failed: {str(e)}"
    
    async def _create_plan(self, input_text: str) -> str:
        """Create a comprehensive plan for a task."""
        task = self._extract_task(input_text, ['plan', 'planning'])
        
        if not task:
            return "❌ Please specify what to plan: 'plan <task>'"
        
        plan = f"""📋 Project Plan: {task}

🎯 Objective:
{task}

📊 Project Overview:
• Goal: Successfully complete {task}
• Scope: Define boundaries and deliverables
• Timeline: Estimate duration and milestones
• Resources: Identify required tools and skills

🔧 Phase 1: Preparation
• Research and information gathering
• Requirement analysis and documentation
• Resource assessment and allocation
• Risk identification and mitigation

🔧 Phase 2: Planning
• Detailed task breakdown
• Timeline and milestone creation
• Resource assignment and scheduling
• Quality standards definition

🔧 Phase 3: Execution
• Implementation according to plan
• Progress monitoring and tracking
• Issue resolution and adaptation
• Quality assurance and testing

🔧 Phase 4: Completion
• Final review and validation
• Documentation and handover
• Lessons learned and improvements
• Project closure and celebration

📈 Success Metrics:
• Timely completion of milestones
• Quality standards met
• Budget adherence
• Stakeholder satisfaction

⚠️ Risk Management:
• Identify potential obstacles
• Develop contingency plans
• Regular progress reviews
• Adaptive planning approach"""
        
        return plan
    
    async def _organize_task(self, input_text: str) -> str:
        """Organize a task or project."""
        task = self._extract_task(input_text, ['organize', 'structure'])
        
        if not task:
            return "❌ Please specify what to organize: 'organize <task>'"
        
        organization = f"""🗂️ Task Organization: {task}

📁 Structure Overview:
• Main Project: {task}
• Sub-categories and components
• Dependencies and relationships
• Priority levels and sequencing

📂 Categories:
1. **Core Components**
   • Essential elements and features
   • Primary functionality
   • Critical path items

2. **Supporting Elements**
   • Auxiliary features
   • Documentation and resources
   • Tools and utilities

3. **Administrative Tasks**
   • Planning and coordination
   • Communication and reporting
   • Quality assurance

🔄 Workflow Organization:
• Input → Processing → Output
• Sequential vs parallel tasks
• Handoff points and dependencies
• Review and approval stages

📋 Task Management:
• Priority matrix (urgent/important)
• Time allocation estimates
• Resource assignment
• Progress tracking methods

🎯 Organization Benefits:
• Clear structure and visibility
• Efficient resource utilization
• Improved coordination
• Better risk management"""
        
        return organization
    
    async def _breakdown_task(self, input_text: str) -> str:
        """Break down a complex task into smaller steps."""
        task = self._extract_task(input_text, ['breakdown', 'steps', 'break down'])
        
        if not task:
            return "❌ Please specify what to breakdown: 'breakdown <task>'"
        
        breakdown = f"""🔧 Task Breakdown: {task}

📋 Main Task: {task}

🎯 Step-by-Step Breakdown:

**Step 1: Preparation Phase**
- Define clear objectives and success criteria
- Gather necessary information and resources
- Identify stakeholders and requirements
- Set timeline and milestones

**Step 2: Analysis Phase**
- Analyze current state and gaps
- Identify constraints and limitations
- Evaluate available options and alternatives
- Risk assessment and mitigation planning

**Step 3: Design Phase**
- Create detailed approach and methodology
- Design processes and workflows
- Define deliverables and outputs
- Plan testing and validation

**Step 4: Implementation Phase**
- Execute primary tasks sequentially
- Monitor progress and quality
- Handle issues and adjustments
- Document progress and decisions

**Step 5: Review Phase**
- Evaluate outcomes against objectives
- Identify lessons learned
- Document best practices
- Plan improvements and next steps

⏱️ Time Estimates:
- Step 1: 10-15% of total time
- Step 2: 15-20% of total time
- Step 3: 20-25% of total time
- Step 4: 35-45% of total time
- Step 5: 5-10% of total time

🎯 Success Indicators:
- Each step completed on schedule
- Quality standards maintained
- Stakeholder feedback incorporated
- Final objectives achieved"""
        
        return breakdown
    
    async def _create_roadmap(self, input_text: str) -> str:
        """Create a roadmap for a project."""
        project = self._extract_task(input_text, ['roadmap', 'timeline', 'schedule'])
        
        if not project:
            return "❌ Please specify project for roadmap: 'create roadmap <project>'"
        
        roadmap = f"""🗺️ Project Roadmap: {project}

📅 Timeline Overview:

**Quarter 1: Foundation**
- Month 1: Research and planning
- Month 2: Requirements and design
- Month 3: Initial development setup

**Quarter 2: Development**
- Month 4: Core feature development
- Month 5: Advanced features
- Month 6: Integration and testing

**Quarter 3: Refinement**
- Month 7: User feedback and iteration
- Month 8: Performance optimization
- Month 9: Documentation and training

**Quarter 4: Launch**
- Month 10: Final testing and QA
- Month 11: Deployment preparation
- Month 12: Launch and post-launch support

🎯 Key Milestones:
• Project Kickoff (Week 1)
• Requirements Complete (Week 4)
• Design Approval (Week 8)
• Alpha Release (Week 20)
• Beta Release (Week 32)
• Final Launch (Week 48)

📊 Progress Tracking:
• Weekly status updates
• Monthly milestone reviews
• Quarterly strategic assessments
• Annual performance evaluation

⚡ Critical Path Items:
• Core functionality development
• Integration testing
• User acceptance testing
• Final deployment preparation

🔄 Iteration Points:
• Sprint reviews every 2 weeks
• Monthly stakeholder updates
• Quarterly roadmap adjustments
• Annual strategic planning"""
        
        return roadmap
    
    async def _develop_strategy(self, input_text: str) -> str:
        """Develop a strategy for achieving a goal."""
        goal = self._extract_task(input_text, ['strategy', 'approach'])
        
        if not goal:
            return "❌ Please specify goal for strategy: 'develop strategy <goal>'"
        
        strategy = f"""🎯 Strategic Approach: {goal}

🧭 Vision Statement:
Successfully achieve {goal} through systematic planning and execution

🎪 Strategic Pillars:

**Pillar 1: People & Skills**
• Identify required competencies
• Build or acquire necessary skills
• Foster collaboration and teamwork
• Continuous learning and development

**Pillar 2: Processes & Methods**
• Define efficient workflows
• Establish quality standards
• Implement best practices
• Create feedback loops

**Pillar 3: Technology & Tools**
• Select appropriate technologies
• Build robust infrastructure
• Automate where possible
• Ensure scalability and reliability

**Pillar 4: Resources & Budget**
• Allocate necessary resources
• Manage budget effectively
• Optimize resource utilization
• Plan for contingencies

📈 Implementation Strategy:

**Phase 1: Assessment (Weeks 1-2)**
• Current state analysis
• Gap identification
• Resource evaluation
• Risk assessment

**Phase 2: Planning (Weeks 3-4)**
• Detailed action plan
• Resource allocation
• Timeline development
• Success metrics definition

**Phase 3: Execution (Weeks 5-12)**
• Implementation of initiatives
• Progress monitoring
• Course corrections
• Stakeholder communication

**Phase 4: Optimization (Weeks 13-16)**
• Performance analysis
• Process refinement
• Scaling successful approaches
• Long-term sustainability planning

🎯 KPIs and Metrics:
• Progress milestones achieved
• Resource utilization efficiency
• Quality standards met
• Stakeholder satisfaction scores

⚠️ Risk Mitigation:
• Regular progress reviews
• Contingency planning
• Stakeholder engagement
• Adaptive management approach"""
        
        return strategy
    
    def _extract_task(self, input_text: str, keywords: list) -> str:
        """Extract the main task from input text."""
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
        planning_keywords = ['plan', 'planning', 'organize', 'breakdown', 'steps', 'break down', 'roadmap', 'timeline', 'schedule', 'strategy', 'approach']
        input_lower = input_text.lower()
        return any(keyword in input_lower for keyword in planning_keywords)
