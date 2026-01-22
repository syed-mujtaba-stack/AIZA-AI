import chainlit as cl
from openai import AsyncOpenAI
from dotenv import load_dotenv
import os

# Import agent system
from utils.router import AgentRouter
from agents import FileAgent, ResearchAgent, CodingAgent, PlannerAgent

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

# Initialize agent router and register agents
router = AgentRouter()
router.register_agent(FileAgent(), 'file')
router.register_agent(ResearchAgent(), 'research')
router.register_agent(CodingAgent(), 'coding')
router.register_agent(PlannerAgent(), 'planner')

@cl.on_chat_start
async def start():
    await cl.Message(
        content="🤖 Hello! I'm AIZA AI how can I help you today.\n\n💡 **Special agents available:**\n• 📁 File operations (file, folder, read, write)\n• 🔍 Research (search, find, investigate)\n• 💻 Coding (code, debug, generate)\n• 📋 Planning (plan, organize, breakdown)\n\nJust mention what you need, and I'll route you to the right agent!"
    ).send()

@cl.on_message
async def main(message: cl.Message):
    # Check if any agent should handle this message
    agent = router.route(message.content)
    
    if agent:
        try:
            # Route to specialized agent
            agent_response = await agent.run(message.content)
            await cl.Message(content=agent_response).send()
        except Exception as e:
            # Fallback to normal chat if agent fails
            error_msg = f"⚠️ Agent error: {str(e)}\n\nFalling back to normal chat..."
            await cl.Message(content=error_msg).send()
            await _normal_chat_response(message)
    else:
        # Normal chat response
        await _normal_chat_response(message)

async def _normal_chat_response(message: cl.Message):
    """Handle normal chat responses."""
    response = await client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[
            {"role": "system", "content": "You are a helpful AI chatbot. Keep responses concise and friendly."},
            {"role": "user", "content": message.content}
        ]
    )

    await cl.Message(
        content=response.choices[0].message.content
    ).send()
