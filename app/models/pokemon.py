from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict
from datetime import datetime

class CaughtLocation(BaseModel):
    location: str
    date: datetime = Field(default_factory=datetime.utcnow)

class Pokemon(BaseModel):
    name: str  # Nickname given by trainer
    species: str  # Pokemon species (e.g., "Pikachu", "Bulbasaur")
    level: int = Field(5, ge=1, le=100)  # Simple level system like in anime
    friendship: int = Field(70, ge=0, le=255)  # Bond with trainer (anime-style)
    personality: str = "friendly"  # Pokemon's personality trait
    is_shiny: bool = False
    original_trainer: str
    caught_at: CaughtLocation
    
    # Anime-style attributes
    favorite_food: Optional[str] = None
    special_trait: Optional[str] = None  # e.g., "refuses pokeball", "loves to battle"
    backstory: Optional[str] = None  # How they met the trainer
    
    # Simple move list (anime Pokemon don't have strict 4-move limit)
    known_moves: List[str] = Field(default=[], max_items=10)
    signature_move: Optional[str] = None  # Their special/favorite move

class TeamStats(BaseModel):
    total_caught: int = 0
    total_released: int = 0
    favorite_pokemon: Optional[str] = None
    strongest_bond: Optional[str] = None  # Pokemon with highest friendship

class PlayerTeamBase(BaseModel):
    user_id: str
    session_id: str
    active_team: List[Pokemon] = Field(default=[], max_items=6)
    pc_storage: List[Pokemon] = []
    team_stats: TeamStats = TeamStats()

    @validator('active_team')
    def validate_team_size(cls, v):
        if len(v) > 6:
            raise ValueError('Active team cannot have more than 6 Pokemon')
        return v

class PlayerTeamCreate(PlayerTeamBase):
    pass

class PlayerTeamUpdate(BaseModel):
    active_team: Optional[List[Pokemon]] = None
    pc_storage: Optional[List[Pokemon]] = None
    team_stats: Optional[TeamStats] = None

class PlayerTeamInDB(PlayerTeamBase):
    id: str = Field(alias="_id")
    created_at: datetime
    updated_at: datetime

class PlayerTeamResponse(PlayerTeamBase):
    id: str
    created_at: datetime
    updated_at: datetime

# Helper models for team operations
class AddPokemonRequest(BaseModel):
    pokemon: Pokemon
    to_team: bool = True  # True for active team, False for PC

class SwapPokemonRequest(BaseModel):
    team_index: int = Field(ge=0, le=5)
    pc_index: int = Field(ge=0)

class ReleasePokemonRequest(BaseModel):
    pokemon_name: str  # Use name instead of ID for anime feel
    from_team: bool = True  # True from active team, False from PC

# Pokemon encounter model for story events
class PokemonEncounter(BaseModel):
    species: str
    location: str
    context: str  # How they encountered (e.g., "injured in forest", "challenging trainers")
    personality: str = "wild"
    special_circumstances: Optional[str] = None  # e.g., "protecting baby Pokemon"
