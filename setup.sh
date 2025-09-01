#!/bin/bash

echo "🚀 Setting up LangChain Agent with Local LLM..."

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Check if Ollama is installed
if ! command -v ollama &> /dev/null; then
    echo "❌ Ollama is not installed."
    echo "Please install Ollama from: https://ollama.ai/"
    echo "Then run: ollama pull llama2"
    exit 1
fi

# Check if Ollama is running
if ! pgrep -x "ollama" > /dev/null; then
    echo "🔄 Starting Ollama service..."
    ollama serve &
    sleep 5
fi

# Check if llama2 model is available
if ! ollama list | grep -q "llama2"; then
    echo "📥 Downloading llama2 model (this may take a while)..."
    ollama pull llama2
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "🐍 Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📦 Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

echo "✅ Setup complete!"
echo ""
echo "To run the agent:"
echo "1. source venv/bin/activate"
echo "2. python langchain_agent.py"
echo ""
echo "Optional: Set weather API key for weather functionality:"
echo "export OPENWEATHERMAP_API_KEY='your_api_key_here'"
