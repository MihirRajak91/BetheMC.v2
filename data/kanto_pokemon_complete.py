"""
Complete Kanto Pokemon and Battle Data
Comprehensive information for rich story generation and battles
"""

# COMPLETE KANTO POKEMON DATABASE
KANTO_POKEMON_DATABASE = [
    {
        "id": "001_bulbasaur",
        "name": "Bulbasaur",
        "pokedex_number": 1,
        "type": ["Grass", "Poison"],
        "category": "Seed Pokemon",
        "description": "A strange seed was planted on its back at birth. The plant sprouts and grows with this Pokemon.",
        "anime_personality": {
            "common_traits": ["Reliable", "Mature", "Loyal", "Stubborn about evolution"],
            "ash_bulbasaur_traits": ["Leadership qualities", "Mediator among Pokemon", "Protective of weaker Pokemon"],
            "wild_behavior": ["Lives in grasslands", "Sunbathes to photosynthesize", "Protective of territory"]
        },
        "signature_moves": ["Vine Whip", "Razor Leaf", "Sleep Powder", "Solar Beam"],
        "evolution_line": ["Bulbasaur", "Ivysaur", "Venusaur"],
        "habitat": ["Grasslands", "Forests", "Near water sources"],
        "diet": ["Photosynthesis", "Rich soil nutrients", "Occasionally berries"],
        "anime_appearances": {
            "ash_bulbasaur": "Refused evolution to help other Pokemon, acts as team leader",
            "professor_oak": "Common starter Pokemon given to new trainers",
            "wild_encounters": "Leader of Pokemon communities, wise and respected"
        },
        "cultural_significance": "Symbol of growth, patience, and natural wisdom",
        "training_notes": "Responds well to gentle encouragement, dislikes being forced to evolve"
    },
    {
        "id": "004_charmander",
        "name": "Charmander",
        "pokedex_number": 4,
        "type": ["Fire"],
        "category": "Lizard Pokemon",
        "description": "Obviously prefers hot places. When it rains, steam is said to spout from the tip of its tail.",
        "anime_personality": {
            "common_traits": ["Passionate", "Loyal", "Eager to please", "Emotional"],
            "ash_charmander_traits": ["Abandoned but remained loyal", "Fierce protector", "Strong battle spirit"],
            "wild_behavior": ["Lives near volcanoes", "Territorial about flame sources", "Social with own species"]
        },
        "signature_moves": ["Ember", "Scratch", "Fire Fang", "Flamethrower"],
        "evolution_line": ["Charmander", "Charmeleon", "Charizard"],
        "habitat": ["Volcanic areas", "Hot mountains", "Desert regions"],
        "diet": ["High-energy Pokemon food", "Spicy berries", "Occasionally rocks for minerals"],
        "flame_significance": "Tail flame indicates health and emotions - bright when happy, dim when sad",
        "anime_appearances": {
            "ash_charmander": "Loyal despite abandonment, evolved into proud but stubborn Charizard",
            "trainer_stories": "Often represents the bond between trainer and Pokemon through hardship"
        },
        "cultural_significance": "Symbol of passion, loyalty, and the fire of determination",
        "training_notes": "Needs emotional support and encouragement, flame health indicates wellbeing"
    },
    {
        "id": "007_squirtle",
        "name": "Squirtle",
        "pokedex_number": 7,
        "type": ["Water"],
        "category": "Tiny Turtle Pokemon",
        "description": "After birth, its back swells and hardens into a shell. Powerfully sprays foam from its mouth.",
        "anime_personality": {
            "common_traits": ["Playful", "Cool-headed", "Mischievous", "Protective"],
            "ash_squirtle_traits": ["Former gang leader", "Sunglasses-wearing", "Heroic firefighter"],
            "wild_behavior": ["Lives near water", "Swims in groups", "Playful but cautious with strangers"]
        },
        "signature_moves": ["Water Gun", "Tackle", "Withdraw", "Hydro Pump"],
        "evolution_line": ["Squirtle", "Wartortle", "Blastoise"],
        "habitat": ["Lakes", "Rivers", "Coastal areas", "Pokemon Centers with pools"],
        "diet": ["Aquatic plants", "Small fish", "Pokemon food pellets"],
        "shell_abilities": "Can withdraw completely for protection, shell hardens with age",
        "anime_appearances": {
            "squirtle_squad": "Mischievous gang that became heroic firefighters",
            "ash_squirtle": "Loyal team member who balanced playfulness with responsibility"
        },
        "cultural_significance": "Symbol of adaptability, protection, and finding purpose",
        "training_notes": "Enjoys games and challenges, responds to respect for its independence"
    },
    {
        "id": "025_pikachu",
        "name": "Pikachu",
        "pokedex_number": 25,
        "type": ["Electric"],
        "category": "Mouse Pokemon",
        "description": "When several of these Pokemon gather, their electricity could build and cause lightning storms.",
        "anime_personality": {
            "common_traits": ["Energetic", "Loyal", "Stubborn", "Protective"],
            "ash_pikachu_traits": ["Refuses Pokeball", "Incredibly loyal", "Stronger than normal", "Rides on shoulder"],
            "wild_behavior": ["Lives in forests", "Stores electricity in cheeks", "Social with other Pikachu"]
        },
        "signature_moves": ["Thunderbolt", "Quick Attack", "Iron Tail", "Agility"],
        "evolution_line": ["Pichu", "Pikachu", "Raichu"],
        "habitat": ["Forests", "Power plants", "Areas with electrical activity"],
        "diet": ["Berries", "Pokemon food", "Electricity (small amounts)", "Ketchup (Ash's Pikachu)"],
        "electrical_abilities": "Stores electricity in cheek pouches, releases when threatened or excited",
        "anime_appearances": {
            "ash_pikachu": "Main character, symbol of Pokemon franchise, refuses evolution",
            "wild_pikachu": "Rare encounters in Viridian Forest, often in groups"
        },
        "cultural_significance": "Global Pokemon mascot, represents friendship over power",
        "training_notes": "Must earn trust and respect, forcing evolution damages relationship"
    },
    {
        "id": "095_onix",
        "name": "Onix", 
        "pokedex_number": 95,
        "type": ["Rock", "Ground"],
        "category": "Rock Snake Pokemon",
        "description": "As it grows, the stone portions of its body harden to become similar to a diamond, but colored black.",
        "anime_personality": {
            "common_traits": ["Powerful", "Protective", "Gentle despite size", "Patient"],
            "brock_onix_traits": ["Loyal to Brock", "Gentle with smaller Pokemon", "Formidable in battle"],
            "wild_behavior": ["Lives underground", "Creates tunnel systems", "Surfaces during earthquakes"]
        },
        "signature_moves": ["Rock Throw", "Bind", "Slam", "Earthquake"],
        "evolution_line": ["Onix", "Steelix (with Metal Coat)"],
        "habitat": ["Mountains", "Caves", "Underground tunnels"],
        "diet": ["Rocks", "Minerals", "Metal deposits"],
        "physical_traits": "Massive serpentine body made of boulders, grows harder with age",
        "anime_appearances": {
            "brock_onix": "Pewter Gym's main Pokemon, gentle giant despite intimidating appearance",
            "wild_onix": "Encountered in mountain caves, often protective of territory"
        },
        "cultural_significance": "Symbol of strength, endurance, and gentle power",
        "training_notes": "Requires strong bond with trainer, responds to patience and respect"
    }
]

# BATTLE MECHANICS AND STRATEGIES (ANIME STYLE)
ANIME_BATTLE_MECHANICS = [
    {
        "id": "type_effectiveness_anime",
        "concept": "Type Effectiveness in Anime",
        "description": "Type advantages in the anime are more flexible than games, with creativity and bond strength often overcoming type disadvantages.",
        "examples": [
            {
                "battle": "Pikachu vs Onix",
                "type_disadvantage": "Electric vs Ground (normally no effect)",
                "anime_solution": "Sprinkler system creates water, conducts electricity",
                "lesson": "Environmental factors can change battle dynamics"
            },
            {
                "battle": "Charmander vs Squirtle", 
                "type_disadvantage": "Fire vs Water",
                "anime_solution": "Using environment, timing, and non-type moves",
                "lesson": "Strategy and creativity overcome raw type advantage"
            }
        ],
        "anime_principles": [
            "Bond between trainer and Pokemon can overcome type disadvantages",
            "Environmental factors play major role in battles",
            "Creativity and strategy matter more than raw power",
            "Pokemon can learn moves outside their normal type range"
        ]
    },
    {
        "id": "gym_battle_philosophy",
        "concept": "Gym Battle Philosophy",
        "description": "Gym battles test more than just Pokemon strength - they evaluate trainer-Pokemon bonds, strategy, and growth potential.",
        "gym_leader_approaches": {
            "brock": {
                "test": "Determination and type strategy understanding",
                "philosophy": "Rock-solid defense requires patience and planning",
                "pokemon_used": ["Onix", "Geodude"],
                "battlefield": "Rocky terrain with obstacles"
            },
            "misty": {
                "test": "Appreciation for Water Pokemon beauty and power",
                "philosophy": "Water Pokemon are elegant and adaptable",
                "pokemon_used": ["Staryu", "Starmie", "Goldeen"],
                "battlefield": "Swimming pool with platforms"
            },
            "lt_surge": {
                "test": "Power and evolution philosophy",
                "philosophy": "Evolved Pokemon are inherently stronger",
                "pokemon_used": ["Raichu", "Electrode"],
                "battlefield": "Electrified metal platforms"
            }
        },
        "badge_significance": "Each badge represents mastery of specific battle concept or philosophy"
    },
    {
        "id": "pokemon_friendship_battle_effects",
        "concept": "Friendship Effects in Battle",
        "description": "Strong trainer-Pokemon bonds enable extraordinary battle performances beyond normal capabilities.",
        "friendship_phenomena": [
            {
                "effect": "Refusing to faint",
                "description": "Pokemon endures attacks that should knock it out due to strong bond",
                "anime_examples": ["Pikachu enduring multiple super-effective attacks"]
            },
            {
                "effect": "Breaking through paralysis",
                "description": "Pokemon overcomes status conditions through willpower and trust",
                "anime_examples": ["Pokemon shaking off sleep or paralysis when trainer calls"]
            },
            {
                "effect": "Enhanced power",
                "description": "Attacks become more powerful when Pokemon trusts trainer completely",
                "anime_examples": ["Pikachu's Thunderbolt becoming incredibly strong"]
            },
            {
                "effect": "Learning new moves",
                "description": "Pokemon learns moves in emotional moments or to protect trainer",
                "anime_examples": ["Pokemon learning moves to save trainer from danger"]
            }
        ],
        "bond_building_activities": [
            "Sharing meals and caring for Pokemon",
            "Training together and overcoming challenges",
            "Protecting each other in dangerous situations",
            "Understanding Pokemon's personality and preferences"
        ]
    }
]

# KANTO REGION ECOSYSTEM AND POKEMON INTERACTIONS
KANTO_ECOSYSTEM_DETAILS = [
    {
        "id": "route_1_ecosystem",
        "location": "Route 1",
        "description": "Grassland ecosystem perfect for beginning trainers, with common Pokemon that demonstrate basic type interactions and behaviors.",
        "pokemon_inhabitants": {
            "pidgey": {
                "role": "Primary flying predator",
                "behavior": "Hunts Bug Pokemon, nests in tall grass",
                "interaction_with_trainers": "Often first wild Pokemon encountered, relatively docile"
            },
            "rattata": {
                "role": "Ground-dwelling omnivore",
                "behavior": "Forages for berries and insects, active at dawn and dusk",
                "interaction_with_trainers": "Curious but cautious, easily startled"
            },
            "caterpie": {
                "role": "Primary herbivore and decomposer",
                "behavior": "Feeds on leaves, spins silk, evolves quickly",
                "interaction_with_trainers": "Gentle and easy to catch, good for beginners"
            }
        },
        "ecosystem_balance": "Flying types control insect populations, which in turn manage plant growth",
        "seasonal_changes": {
            "spring": "Breeding season, increased activity and territorial behavior",
            "summer": "Peak population, abundant food sources",
            "autumn": "Migration patterns begin, evolution cycles increase",
            "winter": "Reduced activity, some Pokemon hibernate or migrate"
        },
        "trainer_impact": "Heavy trainer traffic affects Pokemon behavior and distribution"
    },
    {
        "id": "viridian_forest_ecosystem",
        "location": "Viridian Forest",
        "description": "Dense forest ecosystem with complex predator-prey relationships and diverse Pokemon habitats.",
        "pokemon_inhabitants": {
            "caterpie_metapod_butterfree": {
                "role": "Primary pollinators and leaf processors",
                "behavior": "Complete metamorphosis cycle, important for forest health",
                "evolutionary_significance": "Demonstrates Pokemon evolution in natural environment"
            },
            "weedle_kakuna_beedrill": {
                "role": "Territorial defenders and pollinators",
                "behavior": "Aggressive when protecting territory, important for flower pollination",
                "danger_level": "Beedrill can be dangerous when hive is threatened"
            },
            "pikachu": {
                "role": "Rare electric specialist",
                "behavior": "Stores forest electrical energy, controls electronic-sensitive areas",
                "habitat_preferences": "Areas with electrical storms, near power sources"
            }
        },
        "forest_zones": {
            "canopy": "Flying Pokemon territory, nesting areas",
            "understory": "Bug Pokemon feeding areas, cocoon attachment sites",
            "forest_floor": "Ground foraging, decomposition zone"
        },
        "conservation_status": "Protected area with restricted trainer access to preserve ecosystem"
    },
    {
        "id": "mt_moon_cave_system",
        "location": "Mt. Moon",
        "description": "Underground cave ecosystem with unique mineral-dependent Pokemon and mysterious lunar connections.",
        "pokemon_inhabitants": {
            "zubat_golbat": {
                "role": "Cave aerial predators",
                "behavior": "Echolocation navigation, feeds on insects and small Pokemon",
                "adaptation": "Blind but excellent hearing and navigation"
            },
            "geodude_graveler": {
                "role": "Mineral processors and cave shapers",
                "behavior": "Feeds on rocks and minerals, creates new tunnel systems",
                "geological_impact": "Shapes cave structure through feeding and movement"
            },
            "clefairy_clefable": {
                "role": "Mysterious lunar dancers",
                "behavior": "Dances under moonlight, connection to Moon Stones",
                "cultural_significance": "Sacred to local communities, rarely seen by humans"
            }
        },
        "mineral_environment": {
            "moon_stones": "Rare evolution stones that affect Clefairy behavior",
            "metal_deposits": "Attract certain Pokemon types, affect cave magnetism",
            "crystal_formations": "Enhance psychic and fairy-type abilities"
        },
        "lunar_phenomena": "Full moon enhances certain Pokemon abilities and behaviors"
    }
]

# TEAM ROCKET DETAILED SCHEMES AND MOTIVATIONS
TEAM_ROCKET_PSYCHOLOGY = [
    {
        "id": "jessie_backstory_motivation",
        "character": "Jessie",
        "background": "Difficult childhood with absent mother (Pokemon nurse), joined Team Rocket for recognition and belonging",
        "core_motivations": [
            "Recognition and fame after childhood neglect",
            "Proving her worth and competence", 
            "Finding family and belonging with James and Meowth",
            "Genuine care for Pokemon despite villain role"
        ],
        "internal_conflicts": [
            "Desires recognition but methods often backfire",
            "Wants to be seen as sophisticated but often acts childish",
            "Cares for Pokemon but participates in theft",
            "Seeks approval from Giovanni who barely notices her"
        ],
        "character_growth_potential": [
            "Learning to find self-worth beyond external validation",
            "Discovering talents beyond Team Rocket schemes",
            "Building genuine relationships and friendships",
            "Redirecting determination toward positive goals"
        ]
    },
    {
        "id": "james_character_depth",
        "character": "James",
        "background": "Wealthy family background, rebelled by joining Team Rocket to escape expectations",
        "core_motivations": [
            "Loyalty to Jessie and friendship with Meowth",
            "Rebellion against family expectations and wealth",
            "Genuine love for Pokemon despite stealing them",
            "Finding acceptance and belonging"
        ],
        "internal_conflicts": [
            "Gentle nature conflicts with villain role",
            "Wealth guilt vs. criminal lifestyle choice",
            "Love for Pokemon vs. Team Rocket missions",
            "Desire to help vs. loyalty to Jessie's schemes"
        ],
        "pokemon_relationships": [
            "Weezing - Beloved partner who shares his gentle nature",
            "Often shows mercy to opponent Pokemon",
            "Secretly helps Pokemon when Jessie isn't looking",
            "Has natural talent for Pokemon care and understanding"
        ]
    },
    {
        "id": "meowth_unique_position",
        "character": "Meowth",
        "background": "Learned human speech to impress female Meowth, rejected by both humans and Pokemon",
        "unique_abilities": [
            "Human speech and comprehension",
            "Walking upright like humans",
            "Understanding both human and Pokemon perspectives",
            "Translating between species"
        ],
        "motivations": [
            "Acceptance from either humans or Pokemon",
            "Proving his worth to Team Rocket organization",
            "Maintaining friendship with Jessie and James",
            "Finding place where he belongs"
        ],
        "tragic_elements": [
            "Rejected by Pokemon for being too human-like",
            "Rejected by humans for being a Pokemon",
            "Constant struggle for identity and acceptance",
            "Sacrificed natural Pokemon abilities for human traits"
        ]
    }
]

if __name__ == "__main__":
    print("🎮 Complete Kanto Pokemon and Battle Data loaded!")
    print("📚 Comprehensive resources for rich story generation:")
    print(f"   • {len(KANTO_POKEMON_DATABASE)} detailed Pokemon profiles")
    print(f"   • {len(ANIME_BATTLE_MECHANICS)} battle mechanic explanations")
    print(f"   • {len(KANTO_ECOSYSTEM_DETAILS)} ecosystem descriptions")
    print(f"   • {len(TEAM_ROCKET_PSYCHOLOGY)} character psychology profiles")
    print("🌟 Ready for integration with seeding system!")
