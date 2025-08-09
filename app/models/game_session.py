from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

class StoryPath(str, Enum):
    NEUTRAL = "neutral"
    ASH_ALIGNED = "ash_aligned"
    GARY_ALIGNED = "gary_aligned"
    INDEPENDENT = "independent"

class RivalRelationship(BaseModel):
    friendship_level: int = Field(50, ge=0, le=100)
    last_interaction: datetime = Field(default_factory=datetime.utcnow)
    story_path: StoryPath = StoryPath.NEUTRAL

class StoryFlag(BaseModel):
    flag: str
    value: Any
    timestamp: datetime = Field(default_factory=datetime.utcnow)

class GymBadge(BaseModel):
    gym_leader: str
    badge_name: str
    completed_at: datetime = Field(default_factory=datetime.utcnow)
    score: Optional[int] = None

class KeyEvent(BaseModel):
    event_id: str
    event_name: str
    completed_at: datetime = Field(default_factory=datetime.utcnow)
    choices: List[str] = []
    outcome: str

class GameData(BaseModel):
    # Current story progress
    current_location: str = "pallet-town"
    current_chapter: int = Field(1, ge=1)
    current_scene: str = "intro"
    
    # Player status
    player_level: int = Field(1, ge=1, le=100)
    money: int = Field(3000, ge=0)
    
    # Story tracking
    story_flags: List[StoryFlag] = []
    
    # Rival relationships
    rival_relationships: Dict[str, RivalRelationship] = {
        "ash": RivalRelationship(),
        "gary": RivalRelationship(friendship_level=30)
    }
    
    # Progress tracking
    gyms_completed: List[GymBadge] = []
    key_events: List[KeyEvent] = []

class GameSessionBase(BaseModel):
    user_id: str
    session_id: str
    game_data: GameData = GameData()
    is_active: bool = True
    playtime: int = 0  # in minutes

class GameSessionCreate(GameSessionBase):
    pass

class GameSessionUpdate(BaseModel):
    game_data: Optional[GameData] = None
    is_active: Optional[bool] = None
    playtime: Optional[int] = None

class GameSessionInDB(GameSessionBase):
    id: str = Field(alias="_id")
    last_saved: datetime
    created_at: datetime
    updated_at: datetime

class GameSessionResponse(GameSessionBase):
    id: str
    last_saved: datetime
    created_at: datetime
    updated_at: datetime
