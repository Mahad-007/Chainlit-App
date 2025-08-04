import chainlit as cl
import asyncio

# Global state for demo
conversation_history = []

@cl.on_chat_start
async def start():
    """Runs when chat starts - similar to Streamlit's main flow"""
    await cl.Message(
        content="🤖 Welcome! I'm a Chainlit chatbot. Ask me anything!",
        actions=[
            cl.Action(name="joke", value="joke", label="Tell me a joke 😄", payload={"action": "joke"}),
            cl.Action(name="fact", value="fact", label="Share a fact 🧠", payload={"action": "fact"})
        ]
    ).send()

@cl.action_callback("joke")
async def on_joke_action(action):
    """Handle joke button click"""
    await cl.Message(content="Why don't scientists trust atoms? Because they make up everything! 😆").send()

@cl.action_callback("fact")
async def on_fact_action(action):
    """Handle fact button click"""
    await cl.Message(content="🌟 Did you know? Python was named after Monty Python's Flying Circus!").send()

@cl.on_message
async def main(message: cl.Message):
    """Handle every user message - core chat logic"""
    user_msg = message.content.lower()
    conversation_history.append(f"User: {message.content}")
    
    # Simulate thinking (great UX feature)
    async with cl.Step(name="thinking") as step:
        await asyncio.sleep(1)
        step.output = "Processing your message..."
    
    # Simple response logic
    if "hello" in user_msg or "hi" in user_msg:
        response = "Hello there! 👋 How can I help you today?"
    elif "how are you" in user_msg:
        response = "I'm doing great! Thanks for asking. I'm here to chat with you! 😊"
    elif "history" in user_msg:
        response = f"We've exchanged {len(conversation_history)} messages so far!"
    else:
        response = f"You said: '{message.content}'. That's interesting! Tell me more."
    
    conversation_history.append(f"Bot: {response}")
    await cl.Message(content=response).send()