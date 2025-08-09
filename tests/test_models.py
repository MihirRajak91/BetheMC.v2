import pytest
from app.models.user import UserCreate, UserProfile, UserSettings
from app.models.pokemon import Pokemon, CaughtLocation
from app.models.game_session import GameData, RivalRelationship
from datetime import datetime

class TestUserModels:
    """Test user-related models"""
    
    def test_user_create_model(self):
        """Test UserCreate model validation"""
        profile = UserProfile(trainer_name="TestTrainer")
        user_data = UserCreate(
            username="testuser",
            email="test@example.com", 
            password="password123",
            profile=profile
        )
        assert user_data.username == "testuser"
        assert user_data.email == "test@example.com"
        assert user_data.profile.trainer_name == "TestTrainer"
    
    def test_user_profile_validation(self):
        """Test UserProfile validation"""
        profile = UserProfile(trainer_name="TestTrainer")
        assert profile.trainer_name == "TestTrainer"
        assert profile.favorite_type == "Normal"  # Default value
    
    def test_user_settings_defaults(self):
        """Test UserSettings default values"""
        settings = UserSettings()
        assert settings.sound_enabled is True
        assert settings.music_volume == 50
        assert settings.text_speed == "medium"
        assert settings.auto_save is True

class TestPokemonModels:
    """Test Pokemon-related models"""
    
    def test_pokemon_model_anime_style(self):
        """Test that Pokemon model supports anime-style attributes"""
        caught_location = CaughtLocation(location="Route 1")
        pokemon = Pokemon(
            name="Sparky",
            species="Pikachu", 
            level=10,
            friendship=80,
            personality="energetic",
            original_trainer="Ash",
            caught_at=caught_location,
            favorite_food="ketchup",
            special_trait="refuses pokeball",
            backstory="Met during thunderstorm",
            known_moves=["Thunderbolt", "Quick Attack"],
            signature_move="Thunderbolt"
        )
        
        assert pokemon.name == "Sparky"
        assert pokemon.species == "Pikachu"
        assert pokemon.personality == "energetic"
        assert pokemon.favorite_food == "ketchup"
        assert pokemon.special_trait == "refuses pokeball"
        assert "Thunderbolt" in pokemon.known_moves
        assert pokemon.signature_move == "Thunderbolt"
    
    def test_pokemon_friendship_validation(self):
        """Test Pokemon friendship level validation"""
        caught_location = CaughtLocation(location="Route 1")
        pokemon = Pokemon(
            name="Buddy",
            species="Bulbasaur",
            original_trainer="Player",
            caught_at=caught_location,
            friendship=255  # Max friendship
        )
        assert pokemon.friendship == 255
    
    def test_pokemon_moves_limit(self):
        """Test that Pokemon can have up to 10 moves (anime style)"""
        caught_location = CaughtLocation(location="Route 1")
        moves = [f"Move{i}" for i in range(10)]
        pokemon = Pokemon(
            name="MoveTest",
            species="Mewtwo",
            original_trainer="Player", 
            caught_at=caught_location,
            known_moves=moves
        )
        assert len(pokemon.known_moves) == 10

class TestGameSessionModels:
    """Test game session models"""
    
    def test_game_data_default_values(self):
        """Test GameData default values"""
        game_data = GameData()
        assert game_data.current_location == "pallet-town"
        assert game_data.current_chapter == 1
        assert game_data.player_level == 1
        assert game_data.money == 3000
        assert "ash" in game_data.rival_relationships
        assert "gary" in game_data.rival_relationships
    
    def test_rival_relationships(self):
        """Test rival relationship tracking"""
        game_data = GameData()
        ash_relationship = game_data.rival_relationships["ash"]
        gary_relationship = game_data.rival_relationships["gary"]
        
        assert ash_relationship.friendship_level == 50
        assert gary_relationship.friendship_level == 30
        assert ash_relationship.story_path == "neutral"
        assert gary_relationship.story_path == "neutral"
    
    def test_rival_relationship_model(self):
        """Test RivalRelationship model"""
        relationship = RivalRelationship(
            friendship_level=75,
            story_path="ash_aligned"
        )
        assert relationship.friendship_level == 75
        assert relationship.story_path == "ash_aligned"

if __name__ == "__main__":
    pytest.main([__file__])
