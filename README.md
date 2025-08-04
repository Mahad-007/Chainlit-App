# 🤖 Chainlit Chatbot Example

A simple, interactive chatbot built with Chainlit that demonstrates real-time messaging, action buttons, and conversation management.

## ✨ Features

- **Interactive Welcome Message**: Greets users with action buttons
- **Smart Responses**: Context-aware replies based on user input
- **Action Buttons**: Quick access to jokes and facts
- **Conversation History**: Tracks message count and history
- **Thinking Indicator**: Shows processing status for better UX
- **Real-time Messaging**: Instant responses without page reloads

## 🚀 Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Installation

1. **Clone or download this project**
   ```bash
   git clone <your-repo-url>
   cd Chainlit-chatbot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python -m chainlit run chainlit_example.py
   ```

4. **Open your browser**
   - Navigate to: `http://localhost:8000`
   - Start chatting with your bot!

## 🎯 How It Works

### App Structure

- **`@cl.on_chat_start`**: Runs when a user opens the chat
- **`@cl.action_callback`**: Handles button clicks
- **`@cl.on_message`**: Processes every user message

### Key Features Explained

1. **Welcome Screen**: Users see a greeting with interactive buttons
2. **Action Buttons**: 
   - "Tell me a joke 😄" - Shares a science joke
   - "Share a fact 🧠" - Provides a Python fact
3. **Message Processing**: 
   - Recognizes greetings ("hello", "hi")
   - Responds to "how are you"
   - Shows conversation history when asked
   - Echoes back other messages with encouragement

## 💬 Example Interactions

```
Bot: 🤖 Welcome! I'm a Chainlit chatbot. Ask me anything!
[Tell me a joke 😄] [Share a fact 🧠]

User: Hello!
Bot: Hello there! 👋 How can I help you today?

User: How are you?
Bot: I'm doing great! Thanks for asking. I'm here to chat with you! 😊

User: Tell me about the history
Bot: We've exchanged 4 messages so far!
```

## 🛠️ Customization

### Adding New Responses

Edit the `main()` function in `chainlit_example.py`:

```python
elif "weather" in user_msg:
    response = "I'm a simple bot and don't have weather data, but I hope it's nice where you are! ☀️"
```

### Adding New Action Buttons

1. Add button to the welcome message:
```python
cl.Action(name="help", value="help", label="Get Help 🆘", payload={"action": "help"})
```

2. Create the callback function:
```python
@cl.action_callback("help")
async def on_help_action(action):
    await cl.Message(content="I can chat with you, tell jokes, and share facts! Just type anything.").send()
```

## 📁 Project Structure

```
Chainlit-chatbot/
├── chainlit_example.py    # Main application file
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── chainlit.md           # Auto-generated Chainlit config
└── .chainlit/            # Auto-generated config folder
    ├── config.toml       # Chainlit configuration
    └── translations/     # Language files
```

## 🔧 Configuration

The app automatically creates a `.chainlit/config.toml` file with default settings. You can modify:

- **Theme colors**
- **UI customizations** 
- **Authentication settings**
- **File upload limits**

## 🚀 Deployment Options

### Local Development
```bash
python -m chainlit run chainlit_example.py
```

### Production Deployment
```bash
python -m chainlit run chainlit_example.py --host 0.0.0.0 --port 8000
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "-m", "chainlit", "run", "chainlit_example.py", "--host", "0.0.0.0", "--port", "8000"]
```

## 🆚 Why Chainlit vs Streamlit?

| Feature | Chainlit | Streamlit |
|---------|----------|-----------|
| **Purpose** | Built for chat interfaces | General web apps |
| **Real-time** | ✅ WebSocket-based | ❌ HTTP request-based |
| **Chat UI** | ✅ Native components | ❌ Requires custom build |
| **Async Support** | ✅ Built-in | ❌ Limited |
| **User Experience** | ✅ Smooth, no reloads | ❌ Page reloads |
| **Scalability** | ✅ Multi-user optimized | ❌ Session state issues |

## 🔮 Next Steps

### Enhance Your Bot

1. **Add AI Integration**:
   ```python
   # Example with OpenAI
   import openai
   response = await openai.ChatCompletion.acreate(...)
   ```

2. **File Upload Support**:
   ```python
   if message.elements:
       for element in message.elements:
           # Process uploaded files
   ```

3. **Streaming Responses**:
   ```python
   msg = cl.Message(content="")
   await msg.send()
   # Update message content in real-time
   ```

4. **Database Integration**:
   - Store conversation history
   - User preferences
   - Analytics data

## 🐛 Troubleshooting

### Common Issues

1. **"chainlit command not found"**
   ```bash
   # Use Python module syntax instead
   python -m chainlit run chainlit_example.py
   ```

2. **Port already in use**
   ```bash
   # Use a different port
   python -m chainlit run chainlit_example.py --port 8001
   ```

3. **Action payload errors**
   - Ensure all `cl.Action` objects have a `payload` parameter

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Chainlit Documentation](https://docs.chainlit.io/)
2. Review the troubleshooting section above
3. Open an issue in this repository

---

**Happy Chatting! 🎉**

Built with ❤️ using [Chainlit](https://chainlit.io/)