#!/usr/bin/env python3
"""
Comprehensive Kanto region database seeding script
Rich data for Pokemon anime-style storytelling and LLM story generation
Updated with extended data collections
"""

import asyncio
import json
import logging
from typing import List, Dict, Any
import sys
import os

# Add the parent directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.services.qdrant_service import QdrantService
from app.services.llm_service import LLMService
from app.core.config import settings

# Import extended data
try:
    from data.extended_kanto_data import (
        EXTENDED_GYM_LEADERS, EXTENDED_ROUTE_DATA, 
        TEAM_ROCKET_SCENARIOS, POKEMON_ECOLOGY_DETAILED
    )
except ImportError:
    # Fallback if extended data not available
    EXTENDED_GYM_LEADERS = []
    EXTENDED_ROUTE_DATA = []
    TEAM_ROCKET_SCENARIOS = []
    POKEMON_ECOLOGY_DETAILED = []

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# COMPREHENSIVE STORY CONTEXTS - Rich anime storylines
STORY_CONTEXTS = [
    {
        "id": "pallet_town_departure",
        "description": "The emotional departure from Pallet Town as new trainers begin their Pokemon journey. Professor Oak gives heartfelt advice about the bond between trainer and Pokemon. The morning sun rises over the small town as dreams take flight.",
        "location": "pallet-town",
        "characters": ["professor-oak", "ash", "gary", "player"],
        "mood": "hopeful-nostalgic",
        "story_phase": "beginning",
        "anime_reference": "Episode 1 - Pokemon I Choose You",
        "key_themes": ["new beginnings", "friendship", "dreams", "growing up"],
        "story_triggers": ["first_pokemon_choice", "leaving_home", "rivalry_establishment"]
    },
    {
        "id": "pikachu_trust_building",
        "description": "The gradual building of trust between Ash and Pikachu. Initially stubborn and unwilling to enter a Pokeball, Pikachu slowly begins to respect Ash's determination and kindness. A pivotal moment in understanding Pokemon partnership.",
        "location": "various",
        "characters": ["ash", "pikachu"],
        "mood": "challenging-heartwarming",
        "story_phase": "character-development",
        "anime_reference": "Episodes 1-5 - Pikachu's gradual acceptance",
        "key_themes": ["trust", "patience", "understanding", "partnership"],
        "story_triggers": ["pokemon_disobedience", "trainer_dedication", "mutual_respect"]
    },
    {
        "id": "team_rocket_trio_schemes",
        "description": "The comedic yet persistent schemes of Jessie, James, and Meowth. Their elaborate plans to steal rare Pokemon always backfire spectacularly, but their determination never wavers. They represent misguided ambition with hidden hearts of gold.",
        "location": "various",
        "characters": ["jessie", "james", "meowth"],
        "mood": "comedic-villainous",
        "story_phase": "recurring-comedy",
        "anime_reference": "Throughout series - Team Rocket encounters",
        "key_themes": ["persistence", "comedy", "misguided loyalty", "redemption"],
        "story_triggers": ["rare_pokemon_sighting", "balloon_entrance", "motto_recitation"]
    },
    {
        "id": "viridian_forest_adventure",
        "description": "The mysterious and enchanting Viridian Forest, where trainers encounter Bug-type Pokemon and learn about Pokemon habitats. Sunlight filters through dense canopy as Caterpie and Weedle go about their daily lives. It's a place of natural wonder and discovery.",
        "location": "viridian-forest",
        "characters": ["samurai", "wild-pokemon"],
        "mood": "mysterious-educational",
        "story_phase": "exploration",
        "anime_reference": "Episode 4 - Challenge of the Samurai",
        "key_themes": ["nature", "pokemon habitats", "growth", "respect for wild pokemon"],
        "story_triggers": ["bug_pokemon_encounter", "samurai_challenge", "forest_navigation"]
    },
    {
        "id": "gym_battle_preparation",
        "description": "The intense preparation and anticipation before a gym battle. Trainers must understand their Pokemon's strengths, the gym leader's strategies, and the type advantages. It's about proving the bond between trainer and Pokemon through challenge.",
        "location": "various-gyms",
        "characters": ["gym-leaders", "trainers"],
        "mood": "determined-focused",
        "story_phase": "challenges",
        "anime_reference": "All gym battles throughout Kanto",
        "key_themes": ["strategy", "growth", "perseverance", "type advantages"],
        "story_triggers": ["gym_approach", "training_montage", "battle_strategy"]
    },
    {
        "id": "pokemon_center_healing",
        "description": "The warm, welcoming atmosphere of Pokemon Centers where Nurse Joy tends to injured Pokemon with Chansey's help. It's a place of healing, rest, and community where trainers share stories and Pokemon recover from their adventures.",
        "location": "pokemon-centers",
        "characters": ["nurse-joy", "chansey"],
        "mood": "peaceful-caring",
        "story_phase": "recovery",
        "anime_reference": "Throughout series - Pokemon Center visits",
        "key_themes": ["healing", "care", "community", "pokemon welfare"],
        "story_triggers": ["pokemon_injury", "rest_needed", "trainer_worry"]
    }
]

# DETAILED CHARACTER DATA - Rich personalities and backgrounds
CHARACTER_DATA = [
    {
        "id": "professor_oak_detailed",
        "character_name": "professor-oak",
        "description": "Professor Samuel Oak is the leading Pokemon researcher in the Kanto region and a father figure to many young trainers. With his warm smile and endless patience, he has dedicated his life to understanding Pokemon and helping new trainers begin their journeys.",
        "personality": "wise, encouraging, patient, grandfatherly, research-focused, kind-hearted",
        "background": "Former Pokemon League Champion turned researcher, mentor to countless trainers",
        "typical_dialogue": [
            "Pokemon are wonderful creatures! The bond between trainer and Pokemon is truly remarkable!",
            "Remember, a Pokemon's trust must be earned through kindness and respect.",
            "Every trainer's journey is unique, but they all start with the same thing - a dream!"
        ],
        "relationships": {
            "ash": "Mentor and friend, sees great potential",
            "gary": "Grandson, proud but wants him to learn humility",
            "player": "New trainer, eager to guide and support"
        },
        "anime_role": "Mentor figure, Pokemon expert, quest giver",
        "motivation": "Advancing Pokemon research and helping trainers grow into caring partners"
    },
    {
        "id": "ash_ketchum_detailed",
        "character_name": "ash",
        "description": "Ash Ketchum is a 10-year-old Pokemon trainer from Pallet Town with an infectious enthusiasm and unwavering determination. Despite his inexperience, his pure heart and genuine care for Pokemon make him a formidable trainer and loyal friend.",
        "personality": "enthusiastic, brave, loyal, determined, sometimes reckless, big-hearted, never gives up",
        "background": "Late starter who overslept on his first day, received Pikachu instead of traditional starter",
        "typical_dialogue": [
            "I'm gonna be the very best Pokemon Master!",
            "Pikachu and I can overcome anything together!",
            "Pokemon aren't just tools for battling - they're our friends and partners!"
        ],
        "relationships": {
            "pikachu": "Best friend and partner, unbreakable bond",
            "gary": "Childhood friend turned rival, competitive but caring",
            "professor-oak": "Mentor and father figure",
            "player": "Potential friend or rival depending on choices"
        },
        "anime_role": "Main protagonist, represents ideal trainer-Pokemon relationships",
        "motivation": "Becoming a Pokemon Master through friendship and understanding"
    }
]

# COMPREHENSIVE LOCATION DATA - Detailed Kanto region
LOCATION_DATA = [
    {
        "id": "pallet_town_detailed",
        "location_name": "pallet-town",
        "description": "Pallet Town is a quiet, picturesque town nestled in a valley surrounded by gentle hills. Known as the birthplace of dreams, this small community has produced many famous Pokemon trainers. Professor Oak's research lab dominates the town center, while cozy houses line tree-shaded streets.",
        "key_features": [
            "Professor Oak's Research Laboratory - center of Pokemon research",
            "Ash Ketchum's house - modest home with caring mother",
            "Gary Oak's house - larger home reflecting Oak family status", 
            "Peaceful neighborhoods with flower gardens",
            "Small central plaza where townspeople gather",
            "Route connections to begin Pokemon journeys"
        ],
        "atmosphere": "peaceful, hopeful, nostalgic, small-town charm, beginning-of-dreams",
        "pokemon_encounters": [
            "Starter Pokemon ceremonies at Oak's lab",
            "Occasional rare Pokemon in Oak's research facility",
            "Domestic Pokemon like Meowth and Pidgey",
            "Pokemon brought by visiting trainers"
        ],
        "anime_significance": "Birthplace of Ash and Gary, starting point of most Kanto journeys"
    }
]

# COMPREHENSIVE POKEMON LORE - Rich anime-style Pokemon data
POKEMON_LORE = [
    {
        "id": "pikachu_comprehensive",
        "pokemon_name": "pikachu",
        "description": "Pikachu, the Electric Mouse Pokemon, is beloved worldwide for its adorable appearance and powerful electric abilities. In the anime, Ash's Pikachu represents the ideal Pokemon-trainer partnership built on mutual respect and friendship rather than dominance.",
        "type": ["Electric"],
        "anime_significance": "Symbol of Pokemon franchise, represents friendship over power, main character's partner",
        "personality_traits": [
            "Loyal to trusted trainers",
            "Stubborn when first met", 
            "Protective of friends",
            "Playful and mischievous",
            "Strong sense of justice",
            "Refuses to evolve (in anime)"
        ],
        "behavioral_patterns": {
            "in_wild": "Lives in forests, stores electricity in cheek pouches, travels in groups",
            "with_trainers": "Forms strong bonds, prefers to stay outside Pokeball, rides on shoulder",
            "in_battle": "Fast and agile, uses electrical attacks strategically, protects weaker Pokemon"
        }
    }
]

# ANIME STORY ARCS AND EVENTS - Major storylines for reference
ANIME_STORY_ARCS = [
    {
        "id": "indigo_league_journey",
        "arc_name": "Indigo League Journey",
        "description": "Ash's initial journey through Kanto to collect eight gym badges and compete in the Pokemon League. This arc establishes core themes of friendship, growth, and the bond between trainer and Pokemon.",
        "major_themes": [
            "Beginning trainer's journey and growth",
            "Importance of Pokemon friendship over power",
            "Learning type advantages and battle strategy",
            "Overcoming personal fears and limitations",
            "The value of perseverance and never giving up"
        ]
    }
]

# KANTO REGION LORE AND WORLD BUILDING
KANTO_WORLD_LORE = [
    {
        "id": "pokemon_trainer_culture",
        "topic": "Pokemon Trainer Culture",
        "description": "The culture and traditions surrounding Pokemon training in the Kanto region, including coming-of-age ceremonies, training philosophies, and social structures.",
        "cultural_elements": {
            "trainer_licensing": "Trainers receive licenses at age 10, marking transition to adulthood",
            "starter_ceremony": "Traditional ceremony where new trainers choose their first Pokemon",
            "gym_challenge": "Rite of passage requiring skill, courage, and Pokemon partnership",
            "league_competition": "Ultimate test of trainer skill and Pokemon bond"
        }
    }
]

async def generate_embeddings_for_data(llm_service: LLMService, data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Generate embeddings for a list of data entries"""
    embedded_data = []
    
    for item in data:
        # Create comprehensive text representation for embedding
        text_parts = []
        
        # Add description
        if "description" in item:
            text_parts.append(item["description"])
        
        # Add personality/traits
        if "personality" in item:
            text_parts.append(f"Personality: {item['personality']}")
        if "personality_traits" in item:
            traits = item['personality_traits']
            if isinstance(traits, list):
                text_parts.append(f"Traits: {', '.join(traits)}")
        
        # Add dialogue
        if "typical_dialogue" in item:
            dialogue = item['typical_dialogue']
            if isinstance(dialogue, list):
                text_parts.append(f"Dialogue: {' | '.join(dialogue)}")
        
        # Add features/locations
        if "key_features" in item:
            text_parts.append(f"Features: {', '.join(item['key_features'])}")
        
        # Add anime significance
        if "anime_significance" in item:
            text_parts.append(f"Anime Significance: {item['anime_significance']}")
        
        # Add themes
        if "key_themes" in item:
            text_parts.append(f"Themes: {', '.join(item['key_themes'])}")
        if "major_themes" in item:
            text_parts.append(f"Major Themes: {', '.join(item['major_themes'])}")
        
        # Add cultural elements
        if "cultural_elements" in item:
            elements = item['cultural_elements']
            if isinstance(elements, dict):
                cultural_text = "; ".join([f"{k}: {v}" for k, v in elements.items()])
                text_parts.append(f"Culture: {cultural_text}")
        
        # Combine all text parts
        text_content = " ".join(text_parts)
        
        try:
            embedding = await llm_service.generate_embedding(text_content)
            embedded_item = {
                "id": item["id"],
                "vector": embedding,
                "payload": item
            }
            embedded_data.append(embedded_item)
            logger.info(f"Generated embedding for: {item['id']}")
        except Exception as e:
            logger.error(f"Failed to generate embedding for {item['id']}: {e}")
    
    return embedded_data

async def seed_comprehensive_database():
    """Seed all Qdrant collections with comprehensive Kanto region data"""
    try:
        # Initialize services
        logger.info("Initializing services...")
        qdrant_service = await QdrantService.initialize()
        llm_service = await LLMService.initialize()
        
        # Generate embeddings for all comprehensive data
        logger.info("Generating embeddings for comprehensive story contexts...")
        story_embeddings = await generate_embeddings_for_data(llm_service, STORY_CONTEXTS)
        
        logger.info("Generating embeddings for detailed character data...")
        character_embeddings = await generate_embeddings_for_data(llm_service, CHARACTER_DATA)
        
        logger.info("Generating embeddings for comprehensive location data...")
        location_embeddings = await generate_embeddings_for_data(llm_service, LOCATION_DATA)
        
        logger.info("Generating embeddings for rich Pokemon lore...")
        pokemon_embeddings = await generate_embeddings_for_data(llm_service, POKEMON_LORE)
        
        logger.info("Generating embeddings for anime story arcs...")
        story_arc_embeddings = await generate_embeddings_for_data(llm_service, ANIME_STORY_ARCS)
        
        logger.info("Generating embeddings for Kanto world lore...")
        world_lore_embeddings = await generate_embeddings_for_data(llm_service, KANTO_WORLD_LORE)
        
        # Generate embeddings for extended data
        gym_leader_embeddings = []
        extended_route_embeddings = []
        team_rocket_embeddings = []
        ecology_embeddings = []
        
        if EXTENDED_GYM_LEADERS:
            logger.info("Generating embeddings for extended gym leader data...")
            gym_leader_embeddings = await generate_embeddings_for_data(llm_service, EXTENDED_GYM_LEADERS)
        
        if EXTENDED_ROUTE_DATA:
            logger.info("Generating embeddings for extended route data...")
            extended_route_embeddings = await generate_embeddings_for_data(llm_service, EXTENDED_ROUTE_DATA)
        
        if TEAM_ROCKET_SCENARIOS:
            logger.info("Generating embeddings for Team Rocket scenarios...")
            team_rocket_embeddings = await generate_embeddings_for_data(llm_service, TEAM_ROCKET_SCENARIOS)
        
        if POKEMON_ECOLOGY_DETAILED:
            logger.info("Generating embeddings for Pokemon ecology data...")
            ecology_embeddings = await generate_embeddings_for_data(llm_service, POKEMON_ECOLOGY_DETAILED)
        
        # Upload to Qdrant collections
        logger.info("Uploading story contexts to Qdrant...")
        await qdrant_service.batch_upsert(
            qdrant_service.collections["STORY_CONTEXTS"],
            [{"id": item["id"], "vector": item["vector"], "payload": item["payload"]} for item in story_embeddings]
        )
        
        logger.info("Uploading character data to Qdrant...")
        await qdrant_service.batch_upsert(
            qdrant_service.collections["CHARACTER_DATA"],
            [{"id": item["id"], "vector": item["vector"], "payload": item["payload"]} for item in character_embeddings]
        )
        
        logger.info("Uploading location data to Qdrant...")
        await qdrant_service.batch_upsert(
            qdrant_service.collections["LOCATION_DATA"],
            [{"id": item["id"], "vector": item["vector"], "payload": item["payload"]} for item in location_embeddings]
        )
        
        logger.info("Uploading Pokemon lore to Qdrant...")
        await qdrant_service.batch_upsert(
            qdrant_service.collections["POKEMON_LORE"],
            [{"id": item["id"], "vector": item["vector"], "payload": item["payload"]} for item in pokemon_embeddings]
        )
        
        # Create additional collections
        logger.info("Creating additional collections...")
        await qdrant_service._create_collection_if_not_exists("anime_story_arcs")
        await qdrant_service._create_collection_if_not_exists("kanto_world_lore")
        await qdrant_service._create_collection_if_not_exists("gym_leaders")
        await qdrant_service._create_collection_if_not_exists("extended_routes")
        await qdrant_service._create_collection_if_not_exists("team_rocket_scenarios")
        await qdrant_service._create_collection_if_not_exists("pokemon_ecology")
        
        logger.info("Uploading anime story arcs...")
        await qdrant_service.batch_upsert(
            "anime_story_arcs",
            [{"id": item["id"], "vector": item["vector"], "payload": item["payload"]} for item in story_arc_embeddings]
        )
        
        logger.info("Uploading Kanto world lore...")
        await qdrant_service.batch_upsert(
            "kanto_world_lore", 
            [{"id": item["id"], "vector": item["vector"], "payload": item["payload"]} for item in world_lore_embeddings]
        )
        
        # Upload extended data collections
        if gym_leader_embeddings:
            logger.info("Uploading extended gym leader data...")
            await qdrant_service.batch_upsert(
                "gym_leaders",
                [{"id": item["id"], "vector": item["vector"], "payload": item["payload"]} for item in gym_leader_embeddings]
            )
        
        if extended_route_embeddings:
            logger.info("Uploading extended route data...")
            await qdrant_service.batch_upsert(
                "extended_routes",
                [{"id": item["id"], "vector": item["vector"], "payload": item["payload"]} for item in extended_route_embeddings]
            )
        
        if team_rocket_embeddings:
            logger.info("Uploading Team Rocket scenarios...")
            await qdrant_service.batch_upsert(
                "team_rocket_scenarios",
                [{"id": item["id"], "vector": item["vector"], "payload": item["payload"]} for item in team_rocket_embeddings]
            )
        
        if ecology_embeddings:
            logger.info("Uploading Pokemon ecology data...")
            await qdrant_service.batch_upsert(
                "pokemon_ecology",
                [{"id": item["id"], "vector": item["vector"], "payload": item["payload"]} for item in ecology_embeddings]
            )
        
        logger.info("🎉 Comprehensive database seeding completed successfully!")
        
        # Print detailed summary
        print("\n" + "="*80)
        print("🎮 POKEMON KANTO JOURNEY - COMPREHENSIVE DATABASE SEEDING SUMMARY")
        print("="*80)
        print(f"✅ Story Contexts: {len(story_embeddings)} rich anime storylines")
        print(f"✅ Character Data: {len(character_embeddings)} detailed character profiles")
        print(f"✅ Location Data: {len(location_embeddings)} comprehensive Kanto locations")
        print(f"✅ Pokemon Lore: {len(pokemon_embeddings)} extensive Pokemon knowledge")
        print(f"✅ Story Arcs: {len(story_arc_embeddings)} major anime storylines")
        print(f"✅ World Lore: {len(world_lore_embeddings)} cultural and ecological data")
        
        # Extended data summary
        extended_total = 0
        if gym_leader_embeddings:
            print(f"✅ Gym Leaders: {len(gym_leader_embeddings)} detailed gym leader profiles")
            extended_total += len(gym_leader_embeddings)
        if extended_route_embeddings:
            print(f"✅ Extended Routes: {len(extended_route_embeddings)} comprehensive route data")
            extended_total += len(extended_route_embeddings)
        if team_rocket_embeddings:
            print(f"✅ Team Rocket: {len(team_rocket_embeddings)} encounter scenarios")
            extended_total += len(team_rocket_embeddings)
        if ecology_embeddings:
            print(f"✅ Pokemon Ecology: {len(ecology_embeddings)} ecosystem descriptions")
            extended_total += len(ecology_embeddings)
        
        total_embeddings = sum([
            len(story_embeddings), len(character_embeddings), len(location_embeddings),
            len(pokemon_embeddings), len(story_arc_embeddings), len(world_lore_embeddings),
            extended_total
        ])
        
        print(f"📊 Total Embeddings: {total_embeddings}")
        print("\n🌟 Rich Data Categories:")
        print("   • Detailed character personalities and relationships")
        print("   • Comprehensive location descriptions and features")
        print("   • Pokemon behavioral patterns and cultural significance")
        print("   • Major anime story arcs and character development")
        print("   • Kanto region ecology and trainer culture")
        print("   • Gym leader battle strategies and philosophies")
        print("   • Team Rocket encounter patterns and comedy")
        print("   • Pokemon ecosystem interactions and conservation")
        print("\n🎯 LLM Story Generation Resources:")
        print("   • Rich character dialogue and personality data")
        print("   • Detailed location atmospheres and features")
        print("   • Pokemon relationship dynamics and behaviors")
        print("   • Cultural context and world-building elements")
        print("   • Anime-authentic storylines and themes")
        print("   • Battle strategies and gym challenge patterns")
        print("="*80)
        print("🚀 Ready to generate rich, anime-authentic Pokemon adventures!")
        print("="*80)
        
    except Exception as e:
        logger.error(f"❌ Comprehensive database seeding failed: {e}")
        raise

async def main():
    """Main function"""
    print("🎮 Pokemon Kanto Journey Game - Comprehensive Database Seeding")
    print("="*80)
    print("📚 Seeding rich data for authentic anime-style storytelling...")
    
    try:
        await seed_comprehensive_database()
    except Exception as e:
        print(f"❌ Seeding failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
