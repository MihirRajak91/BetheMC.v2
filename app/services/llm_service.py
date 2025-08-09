import openai
import httpx
from typing import List, Dict, Any, Optional
import logging
import asyncio
import json
from abc import ABC, abstractmethod

from app.core.config import settings
from app.services.qdrant_service import get_qdrant_service

logger = logging.getLogger(__name__)

class LLMProvider(ABC):
    """Abstract base class for LLM providers"""
    
    @abstractmethod
    async def generate_text(self, prompt: str, max_tokens: int = None) -> str:
        pass
    
    @abstractmethod
    async def generate_embedding(self, text: str) -> List[float]:
        pass

class OpenAIProvider(LLMProvider):
    """OpenAI API provider"""
    
    def __init__(self):
        if not settings.OPENAI_API_KEY:
            raise ValueError("OpenAI API key not provided")
        openai.api_key = settings.OPENAI_API_KEY
    
    async def generate_text(self, prompt: str, max_tokens: int = None) -> str:
        try:
            response = await openai.ChatCompletion.acreate(
                model=settings.LLM_MODEL,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=max_tokens or settings.LLM_MAX_TOKENS,
                temperature=settings.LLM_TEMPERATURE
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            logger.error(f"OpenAI generation error: {e}")
            raise
    
    async def generate_embedding(self, text: str) -> List[float]:
        try:
            response = await openai.Embedding.acreate(
                model="text-embedding-ada-002",
                input=text
            )
            return response.data[0].embedding
        except Exception as e:
            logger.error(f"OpenAI embedding error: {e}")
            raise

class AnthropicProvider(LLMProvider):
    """Anthropic Claude API provider"""
    
    def __init__(self):
        if not settings.ANTHROPIC_API_KEY:
            raise ValueError("Anthropic API key not provided")
        self.api_key = settings.ANTHROPIC_API_KEY
        self.base_url = "https://api.anthropic.com/v1"
    
    async def generate_text(self, prompt: str, max_tokens: int = None) -> str:
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.base_url}/messages",
                    headers={
                        "Authorization": f"Bearer {self.api_key}",
                        "Content-Type": "application/json",
                        "anthropic-version": "2023-06-01"
                    },
                    json={
                        "model": "claude-3-sonnet-20240229",
                        "max_tokens": max_tokens or settings.LLM_MAX_TOKENS,
                        "messages": [{"role": "user", "content": prompt}]
                    }
                )
                response.raise_for_status()
                result = response.json()
                return result["content"][0]["text"]
        except Exception as e:
            logger.error(f"Anthropic generation error: {e}")
            raise
    
    async def generate_embedding(self, text: str) -> List[float]:
        # Anthropic doesn't provide embeddings, fallback to OpenAI
        if settings.OPENAI_API_KEY:
            openai_provider = OpenAIProvider()
            return await openai_provider.generate_embedding(text)
        else:
            raise NotImplementedError("Anthropic embeddings not available, need OpenAI key")

class LLMService:
    """Main service for LLM operations"""
    
    def __init__(self):
        self.provider: Optional[LLMProvider] = None
        self.qdrant_service = None
    
    @classmethod
    async def initialize(cls):
        """Initialize the LLM service"""
        instance = cls()
        await instance._setup_provider()
        instance.qdrant_service = await get_qdrant_service()
        return instance
    
    async def _setup_provider(self):
        """Setup the LLM provider based on available API keys"""
        if settings.OPENAI_API_KEY:
            self.provider = OpenAIProvider()
            logger.info("✅ Using OpenAI provider")
        elif settings.ANTHROPIC_API_KEY:
            self.provider = AnthropicProvider()
            logger.info("✅ Using Anthropic provider")
        else:
            raise ValueError("No LLM API key provided")
    
    async def generate_story_scene(
        self,
        user_context: Dict[str, Any],
        location: str,
        characters: List[str],
        previous_choice: Optional[str] = None
    ) -> Dict[str, Any]:
        """Generate a story scene with choices"""
        try:
            # Get relevant context from Qdrant
            query_text = f"Story scene at {location} with {', '.join(characters)}"
            if previous_choice:
                query_text += f" after choice: {previous_choice}"
            
            query_vector = await self.provider.generate_embedding(query_text)
            
            # Search for relevant contexts
            story_contexts = await self.qdrant_service.search_story_context(
                query_vector, location, characters
            )
            
            character_data = []
            for char in characters:
                char_info = await self.qdrant_service.search_character_data(
                    char, query_vector
                )
                character_data.extend(char_info)
            
            location_data = await self.qdrant_service.search_location_data(
                location, query_vector
            )
            
            # Build context for prompt
            context_info = self._build_context_info(
                story_contexts, character_data, location_data
            )
            
            # Generate the story prompt
            prompt = self._build_story_prompt(
                user_context, location, characters, context_info, previous_choice
            )
            
            # Generate the story scene
            response = await self.provider.generate_text(prompt)
            
            # Parse the response
            scene_data = self._parse_story_response(response)
            
            return scene_data
            
        except Exception as e:
            logger.error(f"Error generating story scene: {e}")
            # Return a fallback scene
            return self._get_fallback_scene(location, characters)
    
    def _build_context_info(
        self,
        story_contexts: List[Dict],
        character_data: List[Dict],
        location_data: List[Dict]
    ) -> str:
        """Build context information from Qdrant search results"""
        context_parts = []
        
        if story_contexts:
            context_parts.append("**Relevant Story Context:**")
            for ctx in story_contexts[:3]:  # Limit to top 3
                context_parts.append(f"- {ctx['payload'].get('description', '')}")
        
        if character_data:
            context_parts.append("**Character Information:**")
            for char in character_data[:3]:
                context_parts.append(f"- {char['payload'].get('description', '')}")
        
        if location_data:
            context_parts.append("**Location Details:**")
            for loc in location_data[:2]:
                context_parts.append(f"- {loc['payload'].get('description', '')}")
        
        return "\n".join(context_parts)
    
    def _build_story_prompt(
        self,
        user_context: Dict[str, Any],
        location: str,
        characters: List[str],
        context_info: str,
        previous_choice: Optional[str] = None
    ) -> str:
        """Build the story generation prompt"""
        
        game_data = user_context.get('game_data', {})
        rival_relationships = game_data.get('rival_relationships', {})
        
        prompt = f"""You are a storyteller for a Pokemon adventure game based on the Kanto region anime storyline.

**Current Situation:**
- Location: {location}
- Characters present: {', '.join(characters)}
- Player level: {game_data.get('player_level', 1)}
- Money: {game_data.get('money', 3000)}

**Character Relationships:**
"""
        
        for rival, data in rival_relationships.items():
            prompt += f"- {rival.title()}: Friendship Level {data.get('friendship_level', 50)}/100\n"
        
        if previous_choice:
            prompt += f"\n**Previous Choice:** {previous_choice}\n"
        
        if context_info:
            prompt += f"\n{context_info}\n"
        
        prompt += f"""
**Task:** Create an engaging story scene that:
1. Follows the Pokemon anime storyline and tone
2. Presents a meaningful situation requiring a decision
3. Includes dialogue from characters when appropriate
4. Provides exactly {settings.MAX_CHOICES_PER_SCENE} distinct choices for the player
5. Each choice should lead to different outcomes

**Response Format (JSON):**
{{
    "scene_id": "unique_scene_identifier",
    "scene_description": "Detailed description of the current scene (2-3 sentences)",
    "dialogue": "Character dialogue if applicable",
    "choices": [
        "Choice 1: [Action/dialogue option]",
        "Choice 2: [Different action/dialogue option]", 
        "Choice 3: [Another action/dialogue option]",
        "Choice 4: [Final action/dialogue option]"
    ],
    "context": {{
        "mood": "adventurous/tense/friendly/etc",
        "key_characters": ["{', '.join(characters)}"],
        "potential_consequences": ["List of what each choice might lead to"]
    }}
}}

Create an immersive Pokemon adventure scene:"""
        
        return prompt
    
    def _parse_story_response(self, response: str) -> Dict[str, Any]:
        """Parse the LLM response into structured data"""
        try:
            # Try to extract JSON from the response
            if "```json" in response:
                json_start = response.find("```json") + 7
                json_end = response.find("```", json_start)
                json_text = response[json_start:json_end].strip()
            elif "{" in response and "}" in response:
                json_start = response.find("{")
                json_end = response.rfind("}") + 1
                json_text = response[json_start:json_end]
            else:
                raise ValueError("No JSON found in response")
            
            parsed = json.loads(json_text)
            
            # Validate required fields
            required_fields = ["scene_id", "scene_description", "choices"]
            for field in required_fields:
                if field not in parsed:
                    raise ValueError(f"Missing required field: {field}")
            
            # Ensure we have the right number of choices
            if len(parsed["choices"]) != settings.MAX_CHOICES_PER_SCENE:
                logger.warning(f"Expected {settings.MAX_CHOICES_PER_SCENE} choices, got {len(parsed['choices'])}")
            
            return parsed
            
        except Exception as e:
            logger.error(f"Error parsing story response: {e}")
            logger.error(f"Response was: {response}")
            raise
    
    def _get_fallback_scene(self, location: str, characters: List[str]) -> Dict[str, Any]:
        """Get a fallback scene if generation fails"""
        return {
            "scene_id": f"fallback_{location}",
            "scene_description": f"You find yourself in {location.replace('-', ' ').title()}. The area is quiet, and you notice {', '.join(characters)} nearby.",
            "dialogue": "What would you like to do?",
            "choices": [
                "Approach the other characters",
                "Explore the area alone", 
                "Check your Pokemon team",
                "Look around for items"
            ],
            "context": {
                "mood": "neutral",
                "key_characters": characters,
                "potential_consequences": ["Different story paths based on your choice"]
            }
        }
    
    async def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for text"""
        return await self.provider.generate_embedding(text)

# Global instance
llm_service: Optional[LLMService] = None

async def get_llm_service() -> LLMService:
    """Get the global LLM service instance"""
    global llm_service
    if llm_service is None:
        llm_service = await LLMService.initialize()
    return llm_service
