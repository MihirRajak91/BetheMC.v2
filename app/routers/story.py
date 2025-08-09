from fastapi import APIRouter, HTTPException, Depends, status
from typing import Dict, Any, List
import logging
from bson import ObjectId
from datetime import datetime

from app.models.story import (
    StoryGenerationRequest, StoryResponse, AddChoiceRequest, 
    StoryHistoryResponse, Choice
)
from app.core.database import get_database, Collections
from app.routers.auth import get_current_user
from app.services.llm_service import get_llm_service
from app.services.qdrant_service import get_qdrant_service

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/generate", response_model=StoryResponse)
async def generate_story_scene(
    request: StoryGenerationRequest,
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Generate a new story scene with choices"""
    try:
        # Verify session belongs to user
        session = await db[Collections.GAME_SESSIONS].find_one({
            "_id": ObjectId(request.session_id),
            "user_id": str(current_user["_id"])
        })
        
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Game session not found"
            )
        
        # Get LLM service
        llm_service = await get_llm_service()
        
        # Extract context from game session
        game_data = session.get("game_data", {})
        location = game_data.get("current_location", "pallet-town")
        
        # Determine characters present based on location and story progress
        characters = await _get_characters_for_location(location, game_data)
        
        # Build user context
        user_context = {
            "game_data": game_data,
            "user_preferences": current_user.get("settings", {}),
            "session_id": request.session_id
        }
        
        # Generate story scene
        scene_data = await llm_service.generate_story_scene(
            user_context=user_context,
            location=location,
            characters=characters,
            previous_choice=request.previous_choice
        )
        
        # Create response
        response = StoryResponse(
            scene_id=scene_data["scene_id"],
            scene_description=scene_data["scene_description"],
            dialogue=scene_data.get("dialogue"),
            choices=scene_data["choices"],
            context=scene_data.get("context", {}),
            consequences=scene_data.get("consequences")
        )
        
        logger.info(f"Story scene generated for session: {request.session_id}")
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error generating story scene: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to generate story scene"
        )

@router.post("/choice", response_model=Dict[str, Any])
async def submit_choice(
    session_id: str,
    choice_request: AddChoiceRequest,
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Submit a player choice and update game state"""
    try:
        # Verify session belongs to user
        session = await db[Collections.GAME_SESSIONS].find_one({
            "_id": ObjectId(session_id),
            "user_id": str(current_user["_id"])
        })
        
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Game session not found"
            )
        
        # Get story history
        story_history = await db[Collections.STORY_HISTORIES].find_one({
            "session_id": session_id,
            "user_id": str(current_user["_id"])
        })
        
        if not story_history:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Story history not found"
            )
        
        # Add choice to story history
        await _add_choice_to_history(
            db, story_history, choice_request.chapter_number, 
            choice_request.choice_data, choice_request.chapter_title
        )
        
        # Update game state based on choice
        await _update_game_state_from_choice(
            db, session_id, choice_request.choice_data
        )
        
        # Update user stats
        await _update_user_stats(db, current_user["_id"])
        
        logger.info(f"Choice submitted for session: {session_id}")
        return {
            "message": "Choice submitted successfully",
            "choice": choice_request.choice_data.selected_choice,
            "consequences": choice_request.choice_data.consequences
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error submitting choice: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to submit choice"
        )

@router.get("/history/{session_id}", response_model=StoryHistoryResponse)
async def get_story_history(
    session_id: str,
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Get story history for a session"""
    try:
        story_history = await db[Collections.STORY_HISTORIES].find_one({
            "session_id": session_id,
            "user_id": str(current_user["_id"])
        })
        
        if not story_history:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Story history not found"
            )
        
        response = StoryHistoryResponse(
            id=str(story_history["_id"]),
            **{k: v for k, v in story_history.items() if k != "_id"}
        )
        
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting story history: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get story history"
        )

@router.get("/context/{location}")
async def get_location_context(
    location: str,
    current_user = Depends(get_current_user)
):
    """Get contextual information about a location"""
    try:
        # Get Qdrant service
        qdrant_service = await get_qdrant_service()
        llm_service = await get_llm_service()
        
        # Generate embedding for location query
        query_text = f"Information about {location} in Pokemon Kanto region"
        query_vector = await llm_service.generate_embedding(query_text)
        
        # Search for location data
        location_data = await qdrant_service.search_location_data(
            location, query_vector
        )
        
        # Search for story contexts at this location
        story_contexts = await qdrant_service.search_story_context(
            query_vector, location
        )
        
        return {
            "location": location,
            "location_data": location_data,
            "story_contexts": story_contexts
        }
        
    except Exception as e:
        logger.error(f"Error getting location context: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get location context"
        )

# Helper functions

async def _get_characters_for_location(location: str, game_data: Dict) -> List[str]:
    """Determine which characters are present at a location"""
    # Basic character logic - can be enhanced with more complex rules
    characters = []
    
    if location == "pallet-town":
        characters = ["professor-oak"]
        # Add Ash and Gary based on story progress
        if game_data.get("current_chapter", 1) == 1:
            characters.extend(["ash", "gary"])
    
    elif location == "viridian-city":
        characters = ["nurse-joy"]
        if "gym_challenge" in str(game_data.get("story_flags", [])):
            characters.append("giovanni")
    
    elif location == "pewter-city":
        characters = ["nurse-joy", "brock"]
    
    elif location == "cerulean-city":
        characters = ["nurse-joy", "misty"]
    
    elif location.startswith("route-"):
        # Random encounters with trainers or Team Rocket
        if "team_rocket_active" in str(game_data.get("story_flags", [])):
            characters.extend(["jessie", "james", "meowth"])
        else:
            characters.append("trainer")
    
    # Add Ash and Gary if they're traveling with the player
    if game_data.get("rival_relationships", {}).get("ash", {}).get("story_path") == "traveling_together":
        if "ash" not in characters:
            characters.append("ash")
    
    if game_data.get("rival_relationships", {}).get("gary", {}).get("story_path") == "traveling_together":
        if "gary" not in characters:
            characters.append("gary")
    
    return characters

async def _add_choice_to_history(
    db, story_history: Dict, chapter_number: int, 
    choice_data: Choice, chapter_title: str = None
):
    """Add a choice to the story history"""
    try:
        # Find or create chapter
        chapters = story_history.get("chapters", [])
        chapter = None
        
        for ch in chapters:
            if ch.get("chapter_number") == chapter_number:
                chapter = ch
                break
        
        if not chapter:
            chapter = {
                "chapter_number": chapter_number,
                "title": chapter_title or f"Chapter {chapter_number}",
                "choices": [],
                "completed_at": None,
                "summary": None,
                "key_events": []
            }
            chapters.append(chapter)
        
        # Add choice to chapter
        chapter["choices"].append(choice_data.dict())
        
        # Update the document
        await db[Collections.STORY_HISTORIES].update_one(
            {"_id": story_history["_id"]},
            {
                "$set": {
                    "chapters": chapters,
                    "updated_at": datetime.utcnow()
                }
            }
        )
        
    except Exception as e:
        logger.error(f"Error adding choice to history: {e}")
        raise

async def _update_game_state_from_choice(db, session_id: str, choice_data: Choice):
    """Update game state based on player choice"""
    try:
        updates = {"updated_at": datetime.utcnow()}
        
        # Update rival relationships based on story impact
        if choice_data.story_impact and choice_data.story_impact.rival_relations:
            for rival_impact in choice_data.story_impact.rival_relations:
                character = rival_impact.character
                impact_value = rival_impact.impact_value
                
                # Update friendship level
                field_path = f"game_data.rival_relationships.{character}.friendship_level"
                current_session = await db[Collections.GAME_SESSIONS].find_one(
                    {"_id": ObjectId(session_id)}
                )
                
                if current_session:
                    current_level = current_session.get("game_data", {}).get(
                        "rival_relationships", {}
                    ).get(character, {}).get("friendship_level", 50)
                    
                    new_level = max(0, min(100, current_level + impact_value))
                    updates[field_path] = new_level
                    updates[f"game_data.rival_relationships.{character}.last_interaction"] = datetime.utcnow()
        
        # Add story flags
        if choice_data.story_impact and choice_data.story_impact.story_flags:
            for flag in choice_data.story_impact.story_flags:
                flag_data = {
                    "flag": flag,
                    "value": True,
                    "timestamp": datetime.utcnow()
                }
                updates["$push"] = updates.get("$push", {})
                updates["$push"]["game_data.story_flags"] = flag_data
        
        # Apply updates
        if len(updates) > 1:  # More than just updated_at
            await db[Collections.GAME_SESSIONS].update_one(
                {"_id": ObjectId(session_id)},
                {"$set": updates} if "$push" not in updates else {
                    "$set": {k: v for k, v in updates.items() if k != "$push"},
                    "$push": updates["$push"]
                }
            )
        
    except Exception as e:
        logger.error(f"Error updating game state: {e}")
        raise

async def _update_user_stats(db, user_id: ObjectId):
    """Update user statistics"""
    try:
        await db[Collections.USERS].update_one(
            {"_id": user_id},
            {
                "$inc": {"game_stats.choices_made": 1},
                "$set": {"updated_at": datetime.utcnow()}
            }
        )
    except Exception as e:
        logger.error(f"Error updating user stats: {e}")
        # Don't raise here as it's not critical
