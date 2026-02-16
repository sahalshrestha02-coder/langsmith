"""Base agent for Zenith Steels task automation"""
import os
import sys
from abc import ABC, abstractmethod
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


class BaseAgent(ABC):
    """Base class for all Zenith Steels agents"""

    def __init__(self, name: str, role: str):
        self.name = name
        self.role = role
        # Use GEMINI_API_KEY from .env, or fall back to GOOGLE_API_KEY
        api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("No API key found. Set GEMINI_API_KEY or GOOGLE_API_KEY in .env")
        
        # Optimized LLM configuration for faster responses
        # Lower temperature = faster, more focused responses
        # max_output_tokens limits response size for speed
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            google_api_key=api_key,
            temperature=0,  # Set to 0 for fastest, most deterministic responses
            max_output_tokens=2000,  # Limit tokens to improve response speed
            top_p=0.9,  # Slightly reduce diversity for faster generation
            top_k=40,  # Standard top-k for quality
            timeout=60,  # 60 second timeout
            request_timeout=60,  # Request timeout
        )
        self.chain = None

    @abstractmethod
    def create_prompt_template(self) -> PromptTemplate:
        """Create the prompt template for this agent"""
        pass

    @abstractmethod
    def execute(self, **kwargs) -> str:
        """Execute the agent's task"""
        pass

    def get_agent_info(self) -> dict:
        """Get information about this agent"""
        return {
            "name": self.name,
            "role": self.role,
            "description": self.__doc__ or "",
        }
