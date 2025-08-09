"""
Additional Kanto region data for rich story generation
Extended Pokemon encounters, gym battles, and story scenarios
"""

# EXTENDED GYM LEADER DATA - Detailed profiles for all Kanto gym leaders
EXTENDED_GYM_LEADERS = [
    {
        "id": "brock_harrison_detailed",
        "name": "Brock Harrison",
        "gym": "Pewter Gym",
        "specialty": "Rock-type Pokemon",
        "badge": "Boulder Badge",
        "personality": "Caring, responsible, torn between duty and dreams, excellent Pokemon breeder",
        "background": "Took over gym leadership when father Flint left to train, cares for many younger siblings",
        "philosophy": "Pokemon training requires strength like solid rock, but also gentle care like tending a garden",
        "gym_description": "Rock-filled battlefield with boulders and obstacles, tests endurance and strategy",
        "signature_pokemon": {
            "onix": {
                "personality": "Gentle giant despite massive size, fiercely protective of Brock",
                "battle_style": "Defensive powerhouse, uses size and weight advantage",
                "bond_with_trainer": "Deep trust, communicates through subtle movements"
            },
            "geodude": {
                "personality": "Energetic and eager to battle, loves showing off strength",
                "battle_style": "Direct attacks, rolling and punching techniques",
                "training_notes": "Responds well to encouragement and praise"
            }
        },
        "gym_challenge_style": "Tests trainer's determination and understanding of type advantages",
        "teaching_philosophy": "Pokemon battles should teach both trainer and Pokemon about perseverance",
        "personal_goals": "Dreams of becoming world's greatest Pokemon breeder",
        "family_dynamics": "Eldest of 10 siblings, father figure to younger brothers and sisters",
        "cooking_skills": "Excellent cook, makes Pokemon food and human meals with equal skill",
        "typical_advice": [
            "A Pokemon trainer has to be tough, but also kind to Pokemon",
            "Rock-types may seem hard, but they have gentle hearts",
            "Taking care of Pokemon is more than just battling"
        ]
    },
    {
        "id": "misty_waterflower_detailed", 
        "name": "Misty Waterflower",
        "gym": "Cerulean Gym",
        "specialty": "Water-type Pokemon",
        "badge": "Cascade Badge",
        "personality": "Fiery, tomboyish, competitive, passionate about Water Pokemon, easily angered",
        "background": "Youngest of four sisters, often overshadowed by sisters' water show performances",
        "philosophy": "Water Pokemon are the most beautiful and powerful, like graceful dancers in battle",
        "gym_description": "Large swimming pool with platforms, combines beauty and battle prowess",
        "signature_pokemon": {
            "staryu": {
                "personality": "Mysterious and calm, elegant in battle movements",
                "battle_style": "Speed and agility, spinning attacks and rapid movements",
                "special_abilities": "Can regenerate lost appendages, glows when excited"
            },
            "goldeen": {
                "personality": "Vain and beautiful, loves to show off graceful swimming",
                "battle_style": "Elegant attacks that are both beautiful and effective",
                "performance_skills": "Synchronized swimming and aquatic choreography"
            },
            "psyduck": {
                "personality": "Confused and absent-minded, surprisingly powerful when headache triggers",
                "battle_style": "Unpredictable, psychic powers emerge during headaches",
                "comic_relief": "Often appears at wrong times, causes frustration and laughter"
            }
        },
        "gym_challenge_style": "Combines battle skill with aquatic beauty and grace",
        "sister_relationships": {
            "daisy": "Eldest sister, focuses on water shows and performances",
            "violet": "Middle sister, interested in Pokemon coordination", 
            "lily": "Sister interested in Pokemon fashion and styling"
        },
        "insecurities": "Feels overshadowed by sisters' fame, wants to prove herself as serious trainer",
        "fears": "Terrified of Bug-type Pokemon, especially Caterpie and Weedle",
        "dreams": "Wants to be recognized as skilled Water Pokemon trainer, not just performer",
        "typical_reactions": [
            "Gets angry when called a little kid",
            "Defensive about her sisters' water shows",
            "Passionate when discussing Water Pokemon beauty"
        ]
    },
    {
        "id": "lt_surge_detailed",
        "name": "Lieutenant Surge",
        "gym": "Vermilion Gym",
        "specialty": "Electric-type Pokemon",
        "badge": "Thunder Badge",
        "personality": "Loud, boastful, believes in power through evolution, intimidating but fair",
        "background": "Former military, nicknamed 'Lightning American', believes evolved Pokemon are superior",
        "philosophy": "Evolved Pokemon are stronger than their basic forms, power comes through evolution",
        "gym_description": "Electrified battlefield with metal platforms and electrical hazards",
        "signature_pokemon": {
            "raichu": {
                "personality": "Aggressive and powerful, confident in its evolved status",
                "battle_style": "Overwhelming electrical attacks, raw power over finesse",
                "evolution_story": "Evolved from Pikachu using Thunder Stone for maximum power"
            },
            "electrode": {
                "personality": "Explosive and unpredictable, loves dramatic entrances",
                "battle_style": "Self-destruct tactics and electrical explosions",
                "gym_role": "Creates electrical hazards and dramatic battle atmosphere"
            }
        },
        "military_background": "Served in Pokemon military units, experienced in Pokemon warfare",
        "training_philosophy": "Harsh training builds strong Pokemon, evolution shows commitment to power",
        "gym_challenge_style": "Tests trainer's courage and Pokemon's raw power",
        "cultural_perspective": "American trainer living in Japan, brings different training methods",
        "evolution_beliefs": "Strongly believes evolution makes Pokemon definitively stronger",
        "rivalry_themes": "Challenges Ash's friendship-based training with Pikachu",
        "typical_boasts": [
            "My Pokemon are the most powerful because they're evolved!",
            "You little babies and your unevolved Pokemon make me laugh!",
            "Real trainers evolve their Pokemon for maximum power!"
        ]
    },
    {
        "id": "erika_detailed",
        "name": "Erika",
        "gym": "Celadon Gym",
        "specialty": "Grass-type Pokemon", 
        "badge": "Rainbow Badge",
        "personality": "Gentle, soft-spoken, loves nature and perfume, traditional Japanese aesthetics",
        "background": "Runs perfume shop alongside gym, creates fragrances from Grass Pokemon",
        "philosophy": "Pokemon and plants share natural harmony, beauty comes from natural grace",
        "gym_description": "Indoor garden with greenhouse atmosphere, filled with beautiful plants and flowers",
        "signature_pokemon": {
            "gloom": {
                "personality": "Sleepy and peaceful, enjoys sunny spots in the garden",
                "battle_style": "Status effects and powder attacks, defensive strategies",
                "perfume_connection": "Provides ingredients for Erika's perfume creations"
            },
            "tangela": {
                "personality": "Playful and curious, loves to explore garden areas",
                "battle_style": "Vine attacks and binding moves, nature-based strategies",
                "garden_role": "Helps maintain greenhouse plants and ecosystem"
            },
            "vileplume": {
                "personality": "Elegant and proud of its beautiful flower, enjoys compliments",
                "battle_style": "Powerful petal attacks and toxic spores",
                "signature_feature": "Largest and most beautiful flower in the garden"
            }
        },
        "perfume_business": "Creates natural perfumes using Pokemon essences and plant extracts",
        "gym_challenge_style": "Tests appreciation for natural beauty and Grass Pokemon grace",
        "cultural_interests": "Traditional Japanese flower arranging, tea ceremony, garden design",
        "nature_conservation": "Advocates for protecting natural Pokemon habitats",
        "gentle_approach": "Believes in nurturing Pokemon growth rather than forced training",
        "artistic_pursuits": "Flower arranging, perfume creation, garden landscape design",
        "typical_philosophy": [
            "Pokemon and nature exist in beautiful harmony",
            "True strength comes from natural beauty and grace",
            "Every Pokemon has its own natural fragrance and beauty"
        ]
    },
    {
        "id": "koga_detailed",
        "name": "Koga",
        "gym": "Fuchsia Gym",
        "specialty": "Poison-type Pokemon",
        "badge": "Soul Badge", 
        "personality": "Mysterious, ninja-like, tests trainers through illusion and stealth",
        "background": "Traditional ninja master who uses Pokemon in ninja techniques and illusions",
        "philosophy": "True strength lies in patience, stealth, and understanding hidden techniques",
        "gym_description": "Maze-like dojo with invisible walls, traps, and illusions testing navigation skills",
        "signature_pokemon": {
            "weezing": {
                "personality": "Stealthy and mysterious, enjoys creating smoke screens",
                "battle_style": "Poison gas attacks and battlefield control",
                "ninja_techniques": "Creates concealment and confusion in battles"
            },
            "venomoth": {
                "personality": "Silent and precise, masters of aerial stealth",
                "battle_style": "Status powders and psychic-type moves",
                "special_abilities": "Sleep powder, paralysis powder, poison powder mastery"
            },
            "golbat": {
                "personality": "Fast and elusive, expert at surprise attacks",
                "battle_style": "Speed and confusion tactics, hit-and-run strategies",
                "ninja_role": "Reconnaissance and quick strike missions"
            }
        },
        "ninja_traditions": "Maintains ancient ninja customs and Pokemon training techniques",
        "gym_challenge_style": "Tests mental fortitude, patience, and ability to see through illusions",
        "illusion_mastery": "Uses Pokemon abilities to create complex maze illusions",
        "training_methods": "Emphasizes stealth, patience, and strategic thinking",
        "family_legacy": "Comes from long line of ninja Pokemon trainers",
        "future_path": "Later becomes Elite Four member, specializing in Poison types",
        "philosophical_teachings": [
            "The strongest ninja is one who is never seen",
            "Patience and strategy defeat brute force",
            "True vision sees through all illusions"
        ]
    },
    {
        "id": "sabrina_detailed",
        "name": "Sabrina",
        "gym": "Saffron Gym",
        "specialty": "Psychic-type Pokemon",
        "badge": "Marsh Badge",
        "personality": "Cold, emotionally distant, powerful psychic abilities, struggles with human connection",
        "background": "Powerful psychic who lost touch with emotions, rules gym through telekinetic power",
        "philosophy": "Psychic power transcends physical limitations, emotions are weakness",
        "gym_description": "Teleportation maze with floating platforms and psychic-powered obstacles",
        "signature_pokemon": {
            "alakazam": {
                "personality": "Highly intelligent and calculating, shares Sabrina's emotional distance",
                "battle_style": "Overwhelming psychic attacks and strategic precognition",
                "psychic_bond": "Telepathic connection with Sabrina, amplifies her powers"
            },
            "mr_mime": {
                "personality": "Playful despite Sabrina's coldness, tries to make her laugh",
                "battle_style": "Barrier creation and mime-based confusion tactics",
                "emotional_role": "Represents Sabrina's suppressed playful nature"
            },
            "jynx": {
                "personality": "Elegant and mysterious, understands human emotions deeply",
                "battle_style": "Hypnotic attacks and ice/psychic combinations",
                "healing_potential": "Could help Sabrina reconnect with emotions"
            }
        },
        "psychic_abilities": "Telekinesis, telepathy, precognition, teleportation mastery",
        "emotional_journey": "Gradually learns to reconnect with suppressed emotions and humanity",
        "gym_challenge_style": "Tests mental strength and psychic resistance",
        "childhood_trauma": "Psychic powers manifested early, isolated her from normal relationships",
        "character_development": "Learns that emotions strengthen rather than weaken psychic abilities",
        "relationship_struggles": "Difficulty connecting with others due to overwhelming psychic sensitivity",
        "growth_moments": [
            "Realizing loneliness despite great power",
            "Learning that emotions enhance rather than weaken abilities",
            "Discovering joy through Pokemon partnership"
        ]
    }
]

# DETAILED ROUTE AND AREA DATA
EXTENDED_ROUTE_DATA = [
    {
        "id": "route_2_detailed",
        "location_name": "route-2",
        "description": "Route 2 runs north from Viridian City to Viridian Forest, featuring diverse terrain from grasslands to forest edges. A small house serves as a gate between the route and Diglett's Cave.",
        "terrain_features": [
            "Rolling grasslands with wild Pokemon habitats",
            "Forest edge transition zone",
            "Small pond with Water Pokemon",
            "Rocky outcroppings for Ground Pokemon",
            "Trainer rest areas with benches"
        ],
        "pokemon_encounters": {
            "common": ["Pidgey", "Rattata", "Caterpie", "Weedle"],
            "uncommon": ["Nidoran (male/female)", "Oddish"],
            "rare": ["Pikachu (forest edge only)"]
        },
        "trainer_encounters": [
            "Bug Catcher Sammy with Weedle and Caterpie",
            "Youngster Calvin with Spearow",
            "Lass Robin with Pidgey and Nidoran"
        ],
        "notable_locations": {
            "digletts_cave_entrance": "Hidden entrance to underground tunnel system",
            "forest_transition": "Where grassland gradually becomes forest",
            "trainer_rest_stop": "Covered area with benches and information signs"
        },
        "story_opportunities": [
            "First encounters with Nidoran species",
            "Introduction to type effectiveness with Bug vs Flying",
            "Discovery of hidden cave entrance",
            "Learning about Pokemon habitat transitions"
        ]
    },
    {
        "id": "mt_moon_detailed",
        "location_name": "mt-moon",
        "description": "Mt. Moon is a massive mountain with extensive cave systems, famous for moon stones and rare Pokemon. The caves are filled with Clefairy that come out to dance under the full moon.",
        "cave_systems": {
            "main_passage": "Well-lit tourist route through the mountain",
            "hidden_chambers": "Secret areas where rare Pokemon and items can be found",
            "clefairy_grove": "Sacred area where Clefairy perform moon dances",
            "fossil_chambers": "Deep areas where ancient Pokemon fossils are discovered"
        },
        "pokemon_encounters": {
            "common": ["Zubat", "Geodude", "Paras"],
            "uncommon": ["Clefairy", "Sandshrew"],
            "rare": ["Clefable (full moon nights only)"],
            "fossils": ["Kabuto fossil", "Omanyte fossil"]
        },
        "geological_features": [
            "Moon Stone deposits that glow in darkness",
            "Underground streams and pools",
            "Crystal formations that amplify moonlight",
            "Ancient rock paintings depicting Pokemon",
            "Fossil-rich sedimentary layers"
        ],
        "cultural_significance": [
            "Sacred site for Clefairy moon dancing rituals",
            "Historical fossil discovery location",
            "Legendary connection to space Pokemon",
            "Pilgrimage site for astronomers and researchers"
        ],
        "story_events": [
            "Team Rocket fossil theft operations",
            "Clefairy moon dance ceremonies",
            "Fossil Pokemon revival discoveries",
            "Underground maze navigation challenges"
        ]
    },
    {
        "id": "ss_anne_detailed",
        "location_name": "ss-anne",
        "description": "The S.S. Anne is a luxury cruise ship that visits Vermilion City annually, hosting Pokemon trainers from around the world for battles, trading, and social events.",
        "ship_areas": {
            "battle_decks": "Multiple levels with battle arenas for trainer competitions",
            "trading_halls": "Designated areas for Pokemon trading between international trainers",
            "dining_rooms": "Elegant restaurants serving Pokemon and human cuisine",
            "luxury_suites": "High-end accommodations for wealthy trainers",
            "engine_room": "Lower decks with ship operations and hidden areas"
        },
        "trainer_diversity": [
            "International trainers with foreign Pokemon",
            "Wealthy collectors with rare Pokemon",
            "Ship crew members with Water and Steel types",
            "Tourists on their first Pokemon journey",
            "Seasoned veterans sharing wisdom"
        ],
        "cultural_exchange": [
            "Pokemon from other regions temporarily aboard",
            "Different training philosophies and techniques",
            "International Pokemon battle styles",
            "Trading of region-exclusive items and Pokemon"
        ],
        "story_opportunities": [
            "Learning HM Cut from the ship's captain",
            "International trainer battles and friendships",
            "Seasickness affecting Pokemon battles",
            "Hidden areas and ship exploration",
            "Cultural exchange with foreign trainers"
        ],
        "annual_events": [
            "Global trainer tournament",
            "Rare Pokemon showcase",
            "International trading fair",
            "Cultural celebration with Pokemon performances"
        ]
    }
]

# TEAM ROCKET SCHEMES AND ENCOUNTERS
TEAM_ROCKET_SCENARIOS = [
    {
        "id": "balloon_entrance_classic",
        "scenario_name": "Hot Air Balloon Entrance",
        "description": "Team Rocket arrives in their iconic Meowth-shaped hot air balloon, dramatically reciting their motto before revealing their latest scheme to steal rare Pokemon.",
        "setup_elements": [
            "Dramatic balloon appearance with spotlight",
            "Full Team Rocket motto recitation",
            "Revelation of current scheme",
            "Mechanical contraption or disguise reveal"
        ],
        "motto_sequence": {
            "jessie": "Prepare for trouble!",
            "james": "Make it double!",
            "jessie": "To protect the world from devastation!",
            "james": "To unite all peoples within our nation!",
            "jessie": "To denounce the evils of truth and love!",
            "james": "To extend our reach to the stars above!",
            "jessie": "Jessie!",
            "james": "James!",
            "jessie": "Team Rocket blasts off at the speed of light!",
            "james": "Surrender now, or prepare to fight!",
            "meowth": "Meowth, that's right!"
        },
        "common_schemes": [
            "Fake Pokemon contest to lure rare Pokemon",
            "Mechanical Pokemon robots for capturing",
            "Disguised Pokemon Center or shop",
            "Elaborate trap disguised as helpful service"
        ],
        "comedic_elements": [
            "Overly complicated plans that backfire",
            "Disguises that are obviously fake",
            "Mechanical failures at crucial moments",
            "Meowth breaking character to complain"
        ]
    },
    {
        "id": "disguise_infiltration",
        "scenario_name": "Disguise and Infiltration",
        "description": "Team Rocket infiltrates an event or location using elaborate disguises, often fooling everyone except the most observant trainers and Pokemon.",
        "common_disguises": [
            "Fake gym leaders or contest judges",
            "Pokemon Center nurses or shop owners",
            "Contest coordinators or talent scouts",
            "Scientists or Pokemon researchers",
            "Wealthy Pokemon collectors"
        ],
        "disguise_quality": "Surprisingly convincing visually, but personality quirks give them away",
        "infiltration_goals": [
            "Access to rare Pokemon storage areas",
            "Information about valuable Pokemon locations",
            "Opportunity to steal multiple Pokemon at once",
            "Creating chaos to cover theft operations"
        ],
        "discovery_methods": [
            "Pokemon recognizing their scent or aura",
            "Slip-ups in character roleplay",
            "Accidentally revealing Team Rocket knowledge",
            "Meowth accidentally speaking when pretending to be normal"
        ],
        "escape_methods": [
            "Smoke bombs and confusion tactics",
            "Pre-planned escape routes and vehicles",
            "Mechanical contraptions for quick getaway",
            "Creating distractions while fleeing"
        ]
    },
    {
        "id": "mechanical_pokemon_robots",
        "scenario_name": "Giant Mechanical Pokemon",
        "description": "Team Rocket deploys massive robotic Pokemon designed to capture real Pokemon, usually with obvious design flaws that lead to spectacular failures.",
        "robot_designs": [
            "Giant mechanical Gyarados with net-shooting capabilities",
            "Fake Snorlax robot with vacuum stomach",
            "Mechanical Charizard with flame-proof capture compartments",
            "Robot Alakazam with psychic-mimicking technology"
        ],
        "design_flaws": [
            "Overly complex controls that confuse operators",
            "Weak points that are easily exploited",
            "Power sources that are vulnerable to Pokemon attacks",
            "Poor balance leading to spectacular crashes"
        ],
        "dramatic_reveals": [
            "Robot opens to reveal Team Rocket inside",
            "Fake Pokemon facade falls away to show machinery",
            "Control room becomes visible when damaged",
            "Team Rocket emerges from wreckage after crash"
        ],
        "defeat_patterns": [
            "Electrical attacks overloading circuits",
            "Physical attacks hitting structural weak points",
            "Water attacks causing short circuits",
            "Teamwork between multiple Pokemon overwhelming robot"
        ]
    }
]

# POKEMON BEHAVIORAL PATTERNS AND ECOLOGY
POKEMON_ECOLOGY_DETAILED = [
    {
        "id": "forest_ecosystem_dynamics",
        "ecosystem": "Viridian Forest",
        "description": "Complex ecosystem where Bug, Flying, and Electric Pokemon interact in intricate food webs and territorial relationships.",
        "species_interactions": {
            "predator_prey": [
                "Pidgey hunts Caterpie and Weedle",
                "Pikachu competes with Bug types for berry resources",
                "Beedrill protects territory from Flying types"
            ],
            "symbiotic": [
                "Caterpie silk used by other Pokemon for nests",
                "Bug Pokemon pollinate forest plants",
                "Electric Pokemon deter large predators"
            ],
            "competitive": [
                "Multiple species compete for prime nesting sites",
                "Berry trees are contested resources",
                "Territory boundaries shift seasonally"
            ]
        },
        "seasonal_patterns": {
            "spring": "Breeding season, increased territorial behavior, abundant food",
            "summer": "Peak activity, maximum population, intense competition",
            "autumn": "Migration preparation, food hoarding, evolution cycles",
            "winter": "Reduced activity, hibernation patterns, resource scarcity"
        },
        "habitat_zones": {
            "canopy": "Pidgey nests, Flying type territory, aerial highways",
            "understory": "Bug Pokemon feeding areas, web construction zones",
            "forest_floor": "Ground nesting, decomposer Pokemon, root systems",
            "clearings": "Social areas, mating grounds, human-Pokemon interaction"
        }
    },
    {
        "id": "mountain_cave_ecosystems",
        "ecosystem": "Mt. Moon Cave System",
        "description": "Underground ecosystem supporting Rock, Ground, and occasional Psychic Pokemon in a mineral-rich environment.",
        "cave_zones": {
            "entrance_areas": "Transitional zones with mixed lighting, diverse species",
            "deep_caves": "Adapted species with enhanced senses, minimal light",
            "underground_streams": "Water Pokemon in cave river systems",
            "crystal_chambers": "Psychic Pokemon drawn to mineral formations"
        },
        "adaptation_strategies": {
            "echolocation": "Zubat navigation and hunting techniques",
            "mineral_absorption": "Geodude and rock types feeding on cave minerals",
            "bioluminescence": "Various Pokemon creating light in darkness",
            "enhanced_hearing": "Sound-based communication in echo chambers"
        },
        "mineral_dependencies": [
            "Moon Stones affecting Clefairy evolution and behavior",
            "Metal deposits attracting Steel and Rock types",
            "Crystal formations enhancing Psychic abilities",
            "Rare earth elements influencing Pokemon development"
        ]
    }
]

if __name__ == "__main__":
    print("🎮 Extended Kanto region data loaded!")
    print("📚 Additional resources for rich story generation:")
    print(f"   • {len(EXTENDED_GYM_LEADERS)} detailed gym leader profiles")
    print(f"   • {len(EXTENDED_ROUTE_DATA)} comprehensive route descriptions")
    print(f"   • {len(TEAM_ROCKET_SCENARIOS)} Team Rocket encounter scenarios")
    print(f"   • {len(POKEMON_ECOLOGY_DETAILED)} detailed ecosystem descriptions")
    print("🌟 Ready for integration with main seeding script!")
