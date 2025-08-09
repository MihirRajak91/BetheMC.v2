from fastapi import APIRouter, HTTPException, Depends, status
from typing import List
import logging
from bson import ObjectId
from datetime import datetime

from app.models.user import UserResponse, UserUpdate
from app.models.game_session import GameSessionResponse
from app.models.pokemon import PlayerTeamResponse
from app.core.database import get_database, Collections
from app.routers.auth import get_current_user

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/profile", response_model=UserResponse)
async def get_user_profile(current_user = Depends(get_current_user)):
    """Get user profile information"""
    try:
        user_response = UserResponse(
            id=str(current_user["_id"]),
            **{k: v for k, v in current_user.items() if k not in ["_id", "password_hash"]}
        )
        return user_response
    except Exception as e:
        logger.error(f"Error getting user profile: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get user profile"
        )

@router.put("/profile", response_model=UserResponse)
async def update_user_profile(
    profile_update: UserUpdate,
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Update user profile"""
    try:
        update_data = profile_update.dict(exclude_unset=True)
        if not update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No data to update"
            )
        
        update_data["updated_at"] = datetime.utcnow()
        
        # Update user
        await db[Collections.USERS].update_one(
            {"_id": current_user["_id"]},
            {"$set": update_data}
        )
        
        # Get updated user
        updated_user = await db[Collections.USERS].find_one({"_id": current_user["_id"]})
        
        user_response = UserResponse(
            id=str(updated_user["_id"]),
            **{k: v for k, v in updated_user.items() if k not in ["_id", "password_hash"]}
        )
        
        logger.info(f"User profile updated: {updated_user['username']}")
        return user_response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating user profile: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update user profile"
        )

@router.get("/game-sessions", response_model=List[GameSessionResponse])
async def get_user_game_sessions(
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Get all game sessions for the user"""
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
        logger.error(f"Error getting user game sessions: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get game sessions"
        )

@router.get("/pokemon-teams", response_model=List[PlayerTeamResponse])
async def get_user_pokemon_teams(
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Get all Pokemon teams for the user"""
    try:
        user_id = str(current_user["_id"])
        
        teams = await db[Collections.PLAYER_TEAMS].find(
            {"user_id": user_id}
        ).sort("created_at", -1).to_list(length=None)
        
        response = [
            PlayerTeamResponse(
                id=str(team["_id"]),
                **{k: v for k, v in team.items() if k != "_id"}
            )
            for team in teams
        ]
        
        return response
        
    except Exception as e:
        logger.error(f"Error getting user Pokemon teams: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get Pokemon teams"
        )

@router.get("/stats", response_model=dict)
async def get_user_stats(
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Get comprehensive user statistics"""
    try:
        user_id = str(current_user["_id"])
        
        # Get basic user stats
        basic_stats = current_user.get("game_stats", {})
        
        # Get session count
        session_count = await db[Collections.GAME_SESSIONS].count_documents(
            {"user_id": user_id}
        )
        
        # Get total Pokemon caught across all sessions
        team_stats = await db[Collections.PLAYER_TEAMS].find(
            {"user_id": user_id}
        ).to_list(length=None)
        
        total_pokemon = sum(
            len(team.get("active_team", [])) + len(team.get("pc_storage", []))
            for team in team_stats
        )
        
        # Get story completion stats
        story_histories = await db[Collections.STORY_HISTORIES].find(
            {"user_id": user_id}
        ).to_list(length=None)
        
        total_choices = sum(
            len(chapter.get("choices", []))
            for history in story_histories
            for chapter in history.get("chapters", [])
        )
        
        total_chapters = sum(
            len(history.get("chapters", []))
            for history in story_histories
        )
        
        # Compile comprehensive stats
        comprehensive_stats = {
            **basic_stats,
            "session_count": session_count,
            "total_pokemon_owned": total_pokemon,
            "total_story_choices": total_choices,
            "total_chapters_completed": total_chapters,
            "account_age_days": (datetime.utcnow() - current_user["created_at"]).days,
            "last_active": current_user.get("updated_at", current_user["created_at"])
        }
        
        return comprehensive_stats
        
    except Exception as e:
        logger.error(f"Error getting user stats: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get user statistics"
        )

@router.get("/achievements", response_model=List[dict])
async def get_user_achievements(
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Get user achievements and milestones"""
    try:
        user_id = str(current_user["_id"])
        achievements = []
        
        # Check various achievement criteria
        game_stats = current_user.get("game_stats", {})
        
        # Playtime achievements
        playtime = game_stats.get("total_playtime", 0)
        if playtime >= 60:  # 1 hour
            achievements.append({
                "id": "trainer_dedication_1",
                "name": "Dedicated Trainer",
                "description": "Played for over 1 hour",
                "unlocked_at": current_user.get("updated_at"),
                "category": "playtime"
            })
        
        if playtime >= 300:  # 5 hours
            achievements.append({
                "id": "trainer_dedication_2", 
                "name": "Veteran Trainer",
                "description": "Played for over 5 hours",
                "unlocked_at": current_user.get("updated_at"),
                "category": "playtime"
            })
        
        # Choice achievements
        choices_made = game_stats.get("choices_made", 0)
        if choices_made >= 10:
            achievements.append({
                "id": "decision_maker_1",
                "name": "Decision Maker",
                "description": "Made 10 story choices",
                "unlocked_at": current_user.get("updated_at"),
                "category": "choices"
            })
        
        if choices_made >= 50:
            achievements.append({
                "id": "decision_maker_2",
                "name": "Master Strategist", 
                "description": "Made 50 story choices",
                "unlocked_at": current_user.get("updated_at"),
                "category": "choices"
            })
        
        # Pokemon achievements
        pokemon_caught = game_stats.get("pokemon_caught", 0)
        if pokemon_caught >= 5:
            achievements.append({
                "id": "pokemon_catcher_1",
                "name": "Pokemon Catcher",
                "description": "Caught 5 Pokemon",
                "unlocked_at": current_user.get("updated_at"),
                "category": "pokemon"
            })
        
        # Badge achievements
        badges_earned = game_stats.get("badges_earned", 0)
        if badges_earned >= 1:
            achievements.append({
                "id": "gym_challenger_1",
                "name": "Gym Challenger", 
                "description": "Earned your first gym badge",
                "unlocked_at": current_user.get("updated_at"),
                "category": "badges"
            })
        
        if badges_earned >= 8:
            achievements.append({
                "id": "gym_leader_champion",
                "name": "Gym Leader Champion",
                "description": "Earned all 8 Kanto gym badges",
                "unlocked_at": current_user.get("updated_at"),
                "category": "badges"
            })
        
        return achievements
        
    except Exception as e:
        logger.error(f"Error getting user achievements: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get user achievements"
        )

@router.post("/settings", response_model=UserResponse)
async def update_user_settings(
    settings: dict,
    current_user = Depends(get_current_user),
    db = Depends(get_database)
):
    """Update user settings"""
    try:
        # Validate settings
        valid_settings = ["sound_enabled", "music_volume", "text_speed", "auto_save"]
        filtered_settings = {k: v for k, v in settings.items() if k in valid_settings}
        
        if not filtered_settings:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No valid settings provided"
            )
        
        # Update settings
        update_data = {
            f"settings.{k}": v for k, v in filtered_settings.items()
        }
        update_data["updated_at"] = datetime.utcnow()
        
        await db[Collections.USERS].update_one(
            {"_id": current_user["_id"]},
            {"$set": update_data}
        )
        
        # Get updated user
        updated_user = await db[Collections.USERS].find_one({"_id": current_user["_id"]})
        
        user_response = UserResponse(
            id=str(updated_user["_id"]),
            **{k: v for k, v in updated_user.items() if k not in ["_id", "password_hash"]}
        )
        
        logger.info(f"User settings updated: {updated_user['username']}")
        return user_response
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating user settings: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update user settings"
        )
