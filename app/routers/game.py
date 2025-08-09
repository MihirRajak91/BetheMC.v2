from fastapi import APIRouter, HTTPException, Depends, status
from typing import List, Optional
import logging
from bson import ObjectId
from datetime import datetime
import uuid

from app.models.game_session import (
    GameSessionCreate, GameSessionUpdate, GameSessionResponse, GameData
)
from app.models.pokemon import PlayerTeamCreate, PlayerTeamResponse
from app.models.story import StoryHistoryCreate, StoryHistoryResponse
from app.core.database import get_database, Collections
from app.routers.auth import get_current_user
from app.core.config import settings

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/session", response_model=GameSessionResponse, status_code=status.HTTP_201_CREATED)
async def create_game_session(
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Create a new game session"""
    try:
        user_id = str(current_user["_id"])
        
        # Deactivate any existing active sessions
        await db[Collections.GAME_SESSIONS].update_many(
            {"user_id": user_id, "is_active": True},
            {"$set": {"is_active": False, "updated_at": datetime.utcnow()}}
        )
        
        # Create new session
        session_data = {
            "user_id": user_id,
            "session_id": str(uuid.uuid4()),
            "game_data": {
                "current_location": "pallet-town",
                "current_chapter": 1,
                "current_scene": "intro",
                "player_level": 1,
                "money": 3000,
                "story_flags": [],
                "rival_relationships": {
                    "ash": {
                        "friendship_level": 50,
                        "last_interaction": datetime.utcnow(),
                        "story_path": "neutral"
                    },
                    "gary": {
                        "friendship_level": 30,
                        "last_interaction": datetime.utcnow(),
                        "story_path": "neutral"
                    }
                },
                "gyms_completed": [],
                "key_events": []
            },
            "is_active": True,
            "playtime": 0,
            "last_saved": datetime.utcnow(),
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        
        result = await db[Collections.GAME_SESSIONS].insert_one(session_data)
        session_data["_id"] = result.inserted_id
        
        # Create corresponding empty player team
        team_data = {
            "user_id": user_id,
            "session_id": str(result.inserted_id),
            "active_team": [],
            "pc_storage": [],
            "team_stats": {
                "total_caught": 0,
                "total_released": 0,
                "favorite_pokemon": None,
                "strongest_pokemon": None
            },
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        
        await db[Collections.PLAYER_TEAMS].insert_one(team_data)
        
        # Create story history
        story_data = {
            "user_id": user_id,
            "session_id": str(result.inserted_id),
            "chapters": [],
            "decision_patterns": {
                "most_chosen_type": None,
                "alignment_tendency": "neutral",
                "moral_choices": {
                    "helpfulness": 0,
                    "competitiveness": 0,
                    "kindness": 0,
                    "courage": 0
                }
            },
            "story_path": {
                "main_route": "standard",
                "alternative_events": [],
                "unique_encounters": [],
                "missed_opportunities": []
            },
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        
        await db[Collections.STORY_HISTORIES].insert_one(story_data)
        
        # Create response
        response = GameSessionResponse(
            id=str(result.inserted_id),
            **{k: v for k, v in session_data.items() if k != "_id"}
        )
        
        logger.info(f"New game session created for user: {current_user['username']}")
        return response
        
    except Exception as e:
        logger.error(f"Error creating game session: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create game session"
        )

@router.get("/sessions", response_model=List[GameSessionResponse])
async def get_user_sessions(
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Get all game sessions for current user"""
    try:
        user_id = str(current_user["_id"])
        
        sessions = await db[Collections.GAME_SESSIONS].find(
            {"user_id": user_id}
        ).sort("created_at", -1).to_list(length=None)
        
        response = [
            GameSessionResponse(
                id=str(session["_id"]),
                **{k: v for k, v in session.items() if k != "_id"}
            )
            for session in sessions
        ]
        
        return response
        
    except Exception as e:
        logger.error(f"Error getting user sessions: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get game sessions"
        )

@router.get("/session/{session_id}", response_model=GameSessionResponse)
async def get_game_session(
    session_id: str,
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Get specific game session"""
    try:
        session = await db[Collections.GAME_SESSIONS].find_one({
            "_id": ObjectId(session_id),
            "user_id": str(current_user["_id"])
        })
        
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Game session not found"
            )
        
        response = GameSessionResponse(
            id=str(session["_id"]),
            **{k: v for k, v in session.items() if k != "_id"}
        )
        
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting game session: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get game session"
        )

@router.put("/session/{session_id}", response_model=GameSessionResponse)
async def update_game_session(
    session_id: str,
    session_update: GameSessionUpdate,
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Update game session"""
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
        
        update_data = session_update.dict(exclude_unset=True)
        if not update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No data to update"
            )
        
        update_data["updated_at"] = datetime.utcnow()
        update_data["last_saved"] = datetime.utcnow()
        
        # Update session
        await db[Collections.GAME_SESSIONS].update_one(
            {"_id": ObjectId(session_id)},
            {"$set": update_data}
        )
        
        # Get updated session
        updated_session = await db[Collections.GAME_SESSIONS].find_one({
            "_id": ObjectId(session_id)
        })
        
        response = GameSessionResponse(
            id=str(updated_session["_id"]),
            **{k: v for k, v in updated_session.items() if k != "_id"}
        )
        
        logger.info(f"Game session updated: {session_id}")
        return response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating game session: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update game session"
        )

@router.post("/session/{session_id}/activate")
async def activate_session(
    session_id: str,
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Activate a specific game session"""
    try:
        user_id = str(current_user["_id"])
        
        # Verify session exists and belongs to user
        session = await db[Collections.GAME_SESSIONS].find_one({
            "_id": ObjectId(session_id),
            "user_id": user_id
        })
        
        if not session:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Game session not found"
            )
        
        # Deactivate all other sessions
        await db[Collections.GAME_SESSIONS].update_many(
            {"user_id": user_id, "is_active": True},
            {"$set": {"is_active": False, "updated_at": datetime.utcnow()}}
        )
        
        # Activate this session
        await db[Collections.GAME_SESSIONS].update_one(
            {"_id": ObjectId(session_id)},
            {"$set": {"is_active": True, "updated_at": datetime.utcnow()}}
        )
        
        logger.info(f"Session activated: {session_id}")
        return {"message": "Session activated successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error activating session: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to activate session"
        )

@router.delete("/session/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_game_session(
    session_id: str,
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Delete a game session and all related data"""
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
        
        # Delete all related data
        await db[Collections.PLAYER_TEAMS].delete_many({"session_id": session_id})
        await db[Collections.INVENTORIES].delete_many({"session_id": session_id})
        await db[Collections.STORY_HISTORIES].delete_many({"session_id": session_id})
        
        # Delete the session
        await db[Collections.GAME_SESSIONS].delete_one({"_id": ObjectId(session_id)})
        
        logger.info(f"Game session deleted: {session_id}")
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting game session: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete game session"
        )

@router.get("/active-session", response_model=Optional[GameSessionResponse])
async def get_active_session(
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Get the currently active game session"""
    try:
        session = await db[Collections.GAME_SESSIONS].find_one({
            "user_id": str(current_user["_id"]),
            "is_active": True
        })
        
        if not session:
            return None
        
        response = GameSessionResponse(
            id=str(session["_id"]),
            **{k: v for k, v in session.items() if k != "_id"}
        )
        
        return response
        
    except Exception as e:
        logger.error(f"Error getting active session: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get active session"
        )
