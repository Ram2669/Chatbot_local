#!/usr/bin/env python3
"""
LangChain Agent with Local LLM and Tools
A chatbot that uses Ollama for local LLM and includes weather and web search tools.
"""

import os
import sys
from typing import Optional
from dotenv import load_dotenv
from langchain_community.llms import Ollama
from langchain.agents import initialize_agent, Tool
from langchain.agents import AgentType
from duckduckgo_search import DDGS
import requests

# Load environment variables from .env file
load_dotenv()

class WeatherService:
    """Service for fetching weather information"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENWEATHERMAP_API_KEY")
        
    def get_weather(self, city: str) -> str:
        """Get current weather for a given city"""
        if not self.api_key:
            return (f"Weather service unavailable: No API key provided. "
                   f"Please set OPENWEATHERMAP_API_KEY environment variable or "
                   f"get a free key from openweathermap.org")
        
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric"
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            if "main" in data and "weather" in data:
                temp = data['main']['temp']
                description = data['weather'][0]['description']
                feels_like = data['main']['feels_like']
                humidity = data['main']['humidity']
                
                return (f"Weather in {city}: {temp}°C (feels like {feels_like}°C), "
                       f"{description}, humidity: {humidity}%")
            else:
                return f"Could not fetch weather data for {city}."
                
        except requests.exceptions.RequestException as e:
            return f"Error fetching weather for {city}: {str(e)}"
        except Exception as e:
            return f"Unexpected error getting weather for {city}: {str(e)}"

class CalculatorService:
    """Service for basic calculations"""

    def calculate(self, expression: str) -> str:
        """Safely evaluate mathematical expressions"""
        try:
            # Only allow basic math operations for security
            allowed_chars = set('0123456789+-*/()., ')
            if not all(c in allowed_chars for c in expression):
                return f"Invalid characters in expression: {expression}"

            # Evaluate the expression safely
            result = eval(expression)
            return f"{expression} = {result}"

        except Exception as e:
            return f"Error calculating {expression}: {str(e)}"

class WebSearchService:
    """Service for web search using DuckDuckGo"""
    
    def search(self, query: str, max_results: int = 3) -> str:
        """Search the web for information"""
        try:
            import time
            # Add a small delay to avoid rate limiting
            time.sleep(1)

            results = []
            with DDGS() as ddgs:
                for r in ddgs.text(query, max_results=max_results):
                    # Format each result nicely
                    title = r.get("title", "No title")
                    body = r.get("body", "No description")[:200] + "..." if len(r.get("body", "")) > 200 else r.get("body", "No description")
                    url = r.get("href", "No URL")
                    results.append(f"Title: {title}\nDescription: {body}\nURL: {url}")

            if results:
                return "\n\n---\n\n".join(results)
            else:
                return f"No search results found for: {query}"

        except Exception as e:
            if "Ratelimit" in str(e):
                return f"Web search temporarily unavailable due to rate limiting. Please try again in a moment."
            return f"Error performing web search: {str(e)}"

class LangChainAgent:
    """Main agent class that orchestrates the LLM and tools"""
    
    def __init__(self, model_name: str = "llama2"):
        self.model_name = model_name
        self.llm = None
        self.agent = None
        self.weather_service = WeatherService()
        self.search_service = WebSearchService()
        self.calculator_service = CalculatorService()
        
    def initialize_llm(self):
        """Initialize the local LLM"""
        try:
            print(f"Initializing Ollama with model: {self.model_name}")
            self.llm = Ollama(model=self.model_name)
            
            # Test the LLM
            test_response = self.llm.invoke("Hello, can you respond with just 'OK'?")
            print(f"LLM test successful: {test_response}")
            return True
            
        except Exception as e:
            print(f"Error initializing LLM: {e}")
            print("Make sure Ollama is running and the model is available.")
            print(f"Try running: ollama pull {self.model_name}")
            return False
    
    def create_tools(self):
        """Create the tools for the agent"""
        calculator_tool = Tool(
            name="Calculator",
            func=self.calculator_service.calculate,
            description="Perform basic mathematical calculations. Input should be a mathematical expression like '2+2' or '10*5'."
        )

        weather_tool = Tool(
            name="Weather",
            func=self.weather_service.get_weather,
            description="Get current weather for a given city. Input should be the city name."
        )

        search_tool = Tool(
            name="WebSearch",
            func=self.search_service.search,
            description="Search the web for general information. Input should be a search query."
        )

        return [calculator_tool, weather_tool, search_tool]
    
    def initialize_agent(self):
        """Initialize the agent with tools"""
        if not self.llm:
            raise RuntimeError("LLM not initialized. Call initialize_llm() first.")
            
        tools = self.create_tools()
        
        try:
            self.agent = initialize_agent(
                tools,
                self.llm,
                agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
                verbose=True,
                handle_parsing_errors=True,  # Handle parsing errors gracefully
                max_iterations=3  # Limit iterations to prevent infinite loops
            )
            print("Agent initialized successfully!")
            return True
            
        except Exception as e:
            print(f"Error initializing agent: {e}")
            return False
    
    def chat(self):
        """Start the chat loop"""
        if not self.agent:
            print("Agent not initialized!")
            return
            
        print("\n🤖 LangChain Agent Ready!")
        print("Available commands:")
        print("- Math calculations: 'What is 15 * 7?' or 'Calculate 100 / 4'")
        print("- Ask about weather: 'What's the weather in London?'")
        print("- Search the web: 'Search for latest AI news'")
        print("- General questions: 'Tell me about Python programming'")
        print("- Type 'exit' or 'quit' to stop")
        print("-" * 50)
        
        while True:
            try:
                query = input("\nYou: ").strip()
                
                if query.lower() in ["exit", "quit", "q"]:
                    print("Goodbye! 👋")
                    break
                    
                if not query:
                    continue
                    
                print("\n🤔 Thinking...")
                response = self.agent.run(query)
                print(f"\n🤖 Bot: {response}")
                
            except KeyboardInterrupt:
                print("\n\nGoodbye! 👋")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")
                print("Please try again with a different question.")

def main():
    """Main function to run the agent"""
    print("🚀 Starting LangChain Agent with Local LLM...")
    
    # Create agent instance
    agent = LangChainAgent()
    
    # Initialize LLM
    if not agent.initialize_llm():
        print("Failed to initialize LLM. Exiting.")
        sys.exit(1)
    
    # Initialize agent
    if not agent.initialize_agent():
        print("Failed to initialize agent. Exiting.")
        sys.exit(1)
    
    # Start chat
    agent.chat()

if __name__ == "__main__":
    main()
