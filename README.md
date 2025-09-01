# LangChain Agent with Local LLM

A chatbot powered by LangChain that uses a local LLM (via Ollama) and includes tools for weather information and web search.

## Features

- 🤖 Local LLM using Ollama (llama2 model)
- 🌤️ Weather information tool (OpenWeatherMap API)
- 🔍 Web search tool (DuckDuckGo)
- 💬 Interactive chat interface

## Prerequisites

1. **Python 3.8+**
2. **Ollama** - Install from [https://ollama.ai/](https://ollama.ai/)

## Quick Setup

1. **Run the setup script:**
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

2. **Activate the virtual environment:**
   ```bash
   source venv/bin/activate
   ```

3. **Run the agent:**
   ```bash
   python langchain_agent.py
   ```

## Manual Setup

If you prefer to set up manually:

1. **Install Ollama and pull the model:**
   ```bash
   # Install Ollama from https://ollama.ai/
   ollama pull llama2
   ```

2. **Create virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Optional: Weather API Setup

For weather functionality, get a free API key from [OpenWeatherMap](https://openweathermap.org/api):

```bash
export OPENWEATHERMAP_API_KEY="your_api_key_here"
```

Or add it to your shell profile for persistence.

## Usage Examples

Once running, you can ask questions like:

- "What's the weather in New York?"
- "Search for latest Python news"
- "Tell me about artificial intelligence"
- "What's the weather like in Tokyo and what's happening in Japan?"

## Troubleshooting

### Ollama Issues
- Make sure Ollama is running: `ollama serve`
- Check available models: `ollama list`
- Pull the model if missing: `ollama pull llama2`

### Python Dependencies
- Make sure you're in the virtual environment: `source venv/bin/activate`
- Reinstall dependencies: `pip install -r requirements.txt`

### Weather Tool Not Working
- The weather tool will work without an API key but with limited functionality
- Get a free API key from OpenWeatherMap for full weather features

## Architecture

The code is organized into several classes:

- `WeatherService`: Handles weather API calls
- `WebSearchService`: Handles web search functionality  
- `LangChainAgent`: Main orchestrator that combines LLM with tools

## Dependencies

- `langchain`: Core LangChain framework
- `langchain-community`: Community integrations (Ollama)
- `duckduckgo-search`: Web search functionality
- `requests`: HTTP requests for weather API
- `ollama`: Python client for Ollama
