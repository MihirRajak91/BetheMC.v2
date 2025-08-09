from pydantic import BaseModel, Field, EmailStr
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

class PokemonType(str, Enum):
    NORMAL = "Normal"
    FIRE = "Fire"
    WATER = "Water"
    GRASS = "Grass"
    ELECTRIC = "Electric"
    ICE = "Ice"
    FIGHTING = "Fighting"
    POISON = "Poison"
    GROUND = "Ground"
    FLYING = "Flying"
    PSYCHIC = "Psychic"
    BUG = "Bug"
    ROCK = "Rock"
    GHOST = "Ghost"
    DRAGON = "Dragon"
    DARK = "Dark"
    STEEL = "Steel"
    FAIRY = "Fairy"

class TextSpeed(str, Enum):
    SLOW = "slow"
    MEDIUM = "medium"
    FAST = "fast"

class UserProfile(BaseModel):
    trainer_name: str = Field(..., max_length=15)
    favorite_type: PokemonType = PokemonType.NORMAL
    start_date: datetime = Field(default_factory=datetime.utcnow)

class GameStats(BaseModel):
    total_playtime: int = 0  # in minutes
    stories_completed: int = 0
    choices_made: int = 0
    pokemon_caught: int = 0
    badges_earned: int = 0

class UserSettings(BaseModel):
    sound_enabled: bool = True
    music_volume: int = Field(50, ge=0, le=100)
    text_speed: TextSpeed = TextSpeed.MEDIUM
    auto_save: bool = True

class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr
    profile: UserProfile
    settings: UserSettings = UserSettings()

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=3, max_length=20)
    email: Optional[EmailStr] = None
    profile: Optional[UserProfile] = None
    settings: Optional[UserSettings] = None

class UserInDB(UserBase):
    id: str = Field(alias="_id")
    password_hash: str
    game_stats: GameStats = GameStats()
    created_at: datetime
    updated_at: datetime

class UserResponse(UserBase):
    id: str
    game_stats: GameStats
    created_at: datetime
    updated_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    user_id: Optional[str] = None
