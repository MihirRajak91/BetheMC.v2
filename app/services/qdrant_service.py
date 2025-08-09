from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.http.models import Distance, VectorParams, PointStruct
from typing import List, Dict, Any, Optional
import logging
import asyncio
from concurrent.futures import ThreadPoolExecutor

from app.core.config import settings

logger = logging.getLogger(__name__)

class QdrantService:
    """Service for managing Qdrant vector database operations"""
    
    def __init__(self):
        self.client: Optional[QdrantClient] = None
        self.executor = ThreadPoolExecutor(max_workers=4)
        
        # Collection names
        self.collections = {
            "STORY_CONTEXTS": "story_contexts",
            "CHARACTER_DATA": "character_data", 
            "POKEMON_LORE": "pokemon_lore",
            "LOCATION_DATA": "location_data",
            "DIALOGUE_PATTERNS": "dialogue_patterns",
            "ANIME_EVENTS": "anime_events"
        }
    
    @classmethod
    async def initialize(cls):
        """Initialize the Qdrant service"""
        instance = cls()
        await instance._connect()
        await instance._ensure_collections()
        return instance
    
    async def _connect(self):
        """Connect to Qdrant database"""
        try:
            self.client = QdrantClient(
                url=settings.QDRANT_URL,
                api_key=settings.QDRANT_API_KEY,
                timeout=60
            )
            
            # Test connection
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(
                self.executor, 
                self.client.get_collections
            )
            
            logger.info("✅ Connected to Qdrant successfully")
            
        except Exception as e:
            logger.error(f"❌ Failed to connect to Qdrant: {e}")
            raise
    
    async def _ensure_collections(self):
        """Ensure all required collections exist"""
        try:
            for collection_name in self.collections.values():
                await self._create_collection_if_not_exists(collection_name)
                logger.info(f"✅ Collection '{collection_name}' ready")
                
        except Exception as e:
            logger.error(f"❌ Failed to initialize collections: {e}")
            raise
    
    async def _create_collection_if_not_exists(self, collection_name: str):
        """Create a collection if it doesn't exist"""
        loop = asyncio.get_event_loop()
        
        try:
            # Check if collection exists
            await loop.run_in_executor(
                self.executor,
                self.client.get_collection,
                collection_name
            )
            
        except Exception:
            # Collection doesn't exist, create it
            await loop.run_in_executor(
                self.executor,
                self.client.create_collection,
                collection_name,
                VectorParams(
                    size=settings.QDRANT_COLLECTION_SIZE,
                    distance=Distance.COSINE
                )
            )
            logger.info(f"Created collection: {collection_name}")
    
    async def search_story_context(
        self, 
        query_vector: List[float], 
        location: str = None,
        characters: List[str] = None,
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """Search for relevant story contexts"""
        try:
            # Build filter
            filter_conditions = []
            
            if location:
                filter_conditions.append(
                    models.FieldCondition(
                        key="location",
                        match=models.MatchValue(value=location)
                    )
                )
            
            if characters:
                filter_conditions.append(
                    models.FieldCondition(
                        key="characters",
                        match=models.MatchAny(any=characters)
                    )
                )
            
            search_filter = models.Filter(
                should=filter_conditions
            ) if filter_conditions else None
            
            # Execute search
            loop = asyncio.get_event_loop()
            results = await loop.run_in_executor(
                self.executor,
                self.client.search,
                self.collections["STORY_CONTEXTS"],
                query_vector,
                search_filter,
                limit
            )
            
            return [
                {
                    "id": str(result.id),
                    "score": result.score,
                    "payload": result.payload
                }
                for result in results
            ]
            
        except Exception as e:
            logger.error(f"Error searching story context: {e}")
            return []
    
    async def search_character_data(
        self,
        character_name: str,
        query_vector: List[float],
        context: str = "",
        limit: int = 3
    ) -> List[Dict[str, Any]]:
        """Search for character-specific information"""
        try:
            search_filter = models.Filter(
                must=[
                    models.FieldCondition(
                        key="character_name",
                        match=models.MatchValue(value=character_name.lower())
                    )
                ]
            )
            
            loop = asyncio.get_event_loop()
            results = await loop.run_in_executor(
                self.executor,
                self.client.search,
                self.collections["CHARACTER_DATA"],
                query_vector,
                search_filter,
                limit
            )
            
            return [
                {
                    "id": str(result.id),
                    "score": result.score,
                    "payload": result.payload
                }
                for result in results
            ]
            
        except Exception as e:
            logger.error(f"Error searching character data: {e}")
            return []
    
    async def search_location_data(
        self,
        location: str,
        query_vector: List[float],
        limit: int = 3
    ) -> List[Dict[str, Any]]:
        """Search for location-specific information"""
        try:
            search_filter = models.Filter(
                must=[
                    models.FieldCondition(
                        key="location_name",
                        match=models.MatchValue(value=location.lower())
                    )
                ]
            )
            
            loop = asyncio.get_event_loop()
            results = await loop.run_in_executor(
                self.executor,
                self.client.search,
                self.collections["LOCATION_DATA"],
                query_vector,
                search_filter,
                limit
            )
            
            return [
                {
                    "id": str(result.id),
                    "score": result.score,
                    "payload": result.payload
                }
                for result in results
            ]
            
        except Exception as e:
            logger.error(f"Error searching location data: {e}")
            return []
    
    async def search_pokemon_lore(
        self,
        pokemon_name: str,
        query_vector: List[float],
        limit: int = 3
    ) -> List[Dict[str, Any]]:
        """Search for Pokemon-specific lore and information"""
        try:
            search_filter = models.Filter(
                must=[
                    models.FieldCondition(
                        key="pokemon_name",
                        match=models.MatchValue(value=pokemon_name.lower())
                    )
                ]
            )
            
            loop = asyncio.get_event_loop()
            results = await loop.run_in_executor(
                self.executor,
                self.client.search,
                self.collections["POKEMON_LORE"],
                query_vector,
                search_filter,
                limit
            )
            
            return [
                {
                    "id": str(result.id),
                    "score": result.score,
                    "payload": result.payload
                }
                for result in results
            ]
            
        except Exception as e:
            logger.error(f"Error searching Pokemon lore: {e}")
            return []
    
    async def add_story_context(
        self,
        context_id: str,
        vector: List[float],
        payload: Dict[str, Any]
    ) -> bool:
        """Add a new story context to the database"""
        try:
            point = PointStruct(
                id=context_id,
                vector=vector,
                payload=payload
            )
            
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(
                self.executor,
                self.client.upsert,
                self.collections["STORY_CONTEXTS"],
                [point]
            )
            
            logger.info(f"Added story context: {context_id}")
            return True
            
        except Exception as e:
            logger.error(f"Error adding story context: {e}")
            return False
    
    async def add_character_data(
        self,
        character_id: str,
        vector: List[float],
        payload: Dict[str, Any]
    ) -> bool:
        """Add character data to the database"""
        try:
            point = PointStruct(
                id=character_id,
                vector=vector,
                payload=payload
            )
            
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(
                self.executor,
                self.client.upsert,
                self.collections["CHARACTER_DATA"],
                [point]
            )
            
            logger.info(f"Added character data: {character_id}")
            return True
            
        except Exception as e:
            logger.error(f"Error adding character data: {e}")
            return False
    
    async def batch_upsert(
        self,
        collection_name: str,
        points: List[PointStruct]
    ) -> bool:
        """Batch upsert points to a collection"""
        try:
            loop = asyncio.get_event_loop()
            await loop.run_in_executor(
                self.executor,
                self.client.upsert,
                collection_name,
                points
            )
            
            logger.info(f"Batch upserted {len(points)} points to {collection_name}")
            return True
            
        except Exception as e:
            logger.error(f"Error batch upserting to {collection_name}: {e}")
            return False

# Global instance
qdrant_service: Optional[QdrantService] = None

async def get_qdrant_service() -> QdrantService:
    """Get the global Qdrant service instance"""
    global qdrant_service
    if qdrant_service is None:
        qdrant_service = await QdrantService.initialize()
    return qdrant_service
