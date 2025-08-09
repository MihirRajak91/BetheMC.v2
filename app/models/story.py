from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

class ChoiceType(str, Enum):
    AGGRESSIVE = "aggressive"
    FRIENDLY = "friendly"
    CAUTIOUS = "cautious"
    ADVENTUROUS = "adventurous"

class ImpactType(str, Enum):
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"

class RivalImpact(BaseModel):
    character: str
    impact_type: ImpactType
    impact_value: int

class StoryImpact(BaseModel):
    rival_relations: List[RivalImpact] = []
    story_flags: List[str] = []
    items_gained: List[str] = []
    pokemon_encountered: List[str] = []

class Choice(BaseModel):
    scene_id: str
    scene_name: str
    prompt: str
    available_choices: List[str]
    selected_choice: str
    choice_index: int
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    consequences: List[str] = []
    story_impact: StoryImpact = StoryImpact()

class Chapter(BaseModel):
    chapter_number: int
    title: str
    completed_at: Optional[datetime] = None
    choices: List[Choice] = []
    summary: Optional[str] = None
    key_events: List[str] = []

class MoralChoices(BaseModel):
    helpfulness: int = 0
    competitiveness: int = 0
    kindness: int = 0
    courage: int = 0

class DecisionPatterns(BaseModel):
    most_chosen_type: Optional[ChoiceType] = None
    alignment_tendency: str = "neutral"
    moral_choices: MoralChoices = MoralChoices()

class StoryPath(BaseModel):
    main_route: str
    alternative_events: List[str] = []
    unique_encounters: List[str] = []
    missed_opportunities: List[str] = []

class StoryHistoryBase(BaseModel):
    user_id: str
    session_id: str
    chapters: List[Chapter] = []
    decision_patterns: DecisionPatterns = DecisionPatterns()
    story_path: StoryPath = StoryPath(main_route="standard")

class StoryHistoryCreate(StoryHistoryBase):
    pass

class StoryHistoryUpdate(BaseModel):
    chapters: Optional[List[Chapter]] = None
    decision_patterns: Optional[DecisionPatterns] = None
    story_path: Optional[StoryPath] = None

class StoryHistoryInDB(StoryHistoryBase):
    id: str = Field(alias="_id")
    created_at: datetime
    updated_at: datetime

class StoryHistoryResponse(StoryHistoryBase):
    id: str
    created_at: datetime
    updated_at: datetime

# Request models for story operations
class AddChoiceRequest(BaseModel):
    chapter_number: int
    choice_data: Choice
    chapter_title: Optional[str] = None

class StoryGenerationRequest(BaseModel):
    user_id: str
    session_id: str
    current_context: Dict[str, Any]
    previous_choice: Optional[str] = None

class StoryResponse(BaseModel):
    scene_id: str
    scene_description: str
    dialogue: Optional[str] = None
    choices: List[str]
    context: Dict[str, Any]
    consequences: Optional[List[str]] = None
