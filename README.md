# Pokemon Kanto Journey Game

A decision-making adventure game based on the Pokemon Kanto region anime storyline, where players journey alongside Ash and Gary as rivals, making choices that shape their unique story.

## 🎮 Game Overview

This is an interactive storytelling game where:
- Players start their Pokemon journey in Pallet Town
- Make decisions that affect story progression and character relationships
- Experience the Kanto region following anime storylines with personal twists
- Build relationships with Ash, Gary, and other iconic characters
- Collect Pokemon and earn gym badges through story-driven adventures

## 🏗️ Architecture

### Core Technologies
- **Backend**: FastAPI (Python)
- **Dependency Management**: Poetry
- **Database**: MongoDB (game state, user data)
- **Vector Database**: Qdrant (story contexts, character data)
- **LLM Integration**: OpenAI/Anthropic/Google AI (story generation)
- **Authentication**: JWT tokens

### Key Features
- **Dynamic Story Generation**: LLM creates unique scenes based on player choices
- **Character Relationships**: Rival friendship levels affect story paths
- **Anime-Style Pokemon**: Focus on personality, friendship, and stories rather than stats
- **Progress Tracking**: Detailed story history and decision analytics
- **Multiple Story Paths**: Choices lead to different story branches

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Poetry (will be installed automatically if missing)
- MongoDB
- Qdrant
- LLM API key (OpenAI, Anthropic, or Google AI)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd BetheMC.v2
   ```

2. **Run the setup script**
   ```bash
   python scripts/setup.py
   ```
   
   This will:
   - Check system requirements
   - Install Poetry if needed
   - Set up virtual environment
   - Install all dependencies
   - Set up pre-commit hooks
   - Check service availability

3. **Configure environment**
   Edit `.env` file with your API keys:
   ```bash
   # LLM API Configuration
   OPENAI_API_KEY=your_openai_api_key_here
   # OR
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   
   # Database URLs
   MONGODB_URI=mongodb://localhost:27017/pokemon_game
   QDRANT_URL=http://localhost:6333
   ```

4. **Start required services**
   ```bash
   # Start MongoDB
   mongod
   
   # Start Qdrant
   docker run -p 6333:6333 qdrant/qdrant
   ```

5. **Seed the database**
   ```bash
   poetry run python scripts/seed_database.py
   # OR
   poetry run seed-db
   ```

6. **Run the server**
   ```bash
   poetry run uvicorn main:app --reload
   # OR
   poetry run start
   ```

The API will be available at `http://localhost:8000`

## 📚 Poetry Commands

### Essential Commands
```bash
# Install dependencies
poetry install

# Add new dependency
poetry add fastapi

# Add development dependency
poetry add --group dev pytest

# Run the application
poetry run start

# Seed database
poetry run seed-db

# Run tests
poetry run pytest

# Format code
poetry run black .
poetry run isort .

# Lint code
poetry run flake8 app
poetry run mypy app

# Activate virtual environment
poetry shell

# Show dependency tree
poetry show --tree

# Update dependencies
poetry update
```

### Development Workflow
```bash
# 1. Setup development environment
poetry install
poetry run pre-commit install

# 2. Start development
poetry shell  # Activate virtual environment
uvicorn main:app --reload  # Start server

# 3. Before committing
poetry run black .  # Format code
poetry run isort .  # Sort imports
poetry run flake8 app  # Check linting
poetry run pytest  # Run tests
```

## 📚 API Documentation

### Authentication Endpoints
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user info

### Game Session Endpoints
- `POST /api/game/session` - Create new game session
- `GET /api/game/sessions` - Get user's game sessions
- `GET /api/game/session/{id}` - Get specific session
- `PUT /api/game/session/{id}` - Update session
- `POST /api/game/session/{id}/activate` - Activate session

### Story Generation Endpoints
- `POST /api/story/generate` - Generate new story scene
- `POST /api/story/choice` - Submit player choice
- `GET /api/story/history/{session_id}` - Get story history
- `GET /api/story/context/{location}` - Get location context

### User Management Endpoints
- `GET /api/user/profile` - Get user profile
- `PUT /api/user/profile` - Update profile
- `GET /api/user/stats` - Get user statistics
- `GET /api/user/achievements` - Get achievements

Visit `http://localhost:8000/docs` for interactive API documentation.

## 🎯 Game Flow

1. **Character Creation**: User creates trainer profile
2. **Game Session**: Start new journey in Pallet Town
3. **Story Generation**: LLM creates scenes based on location and context
4. **Decision Making**: Player chooses from 3-4 options
5. **Consequence Processing**: Choice affects relationships and story flags
6. **Progress Tracking**: Game state updates in real-time
7. **Story Continuation**: Next scene generated based on previous choices

## 🗃️ Data Models

### User
- Profile information and trainer details
- Game statistics and achievements
- User preferences and settings

### Game Session
- Current location and story progress
- Rival relationships (Ash, Gary)
- Story flags and key events
- Player level and money

### Pokemon Team (Anime Style)
- Pokemon with personalities and backstories
- Friendship levels instead of complex stats
- Special traits and favorite foods
- Known moves and signature abilities

### Story History
- Detailed choice history by chapter
- Decision patterns and moral alignment
- Story path tracking and consequences

## 🔧 Development

### Project Structure
```
BetheMC.v2/
├── app/
│   ├── core/           # Configuration, database, security
│   ├── models/         # Pydantic models
│   ├── routers/        # API endpoints
│   └── services/       # Business logic (LLM, Qdrant)
├── scripts/            # Utility scripts
├── tests/              # Test suite
├── main.py             # FastAPI application
├── pyproject.toml      # Poetry configuration
└── .pre-commit-config.yaml  # Code quality hooks
```

### Running Tests
```bash
# Run all tests
poetry run pytest

# Run with coverage
poetry run pytest --cov=app

# Run specific test file
poetry run pytest tests/test_models.py

# Run with verbose output
poetry run pytest -v
```

### Code Quality
```bash
# Format code
poetry run black .
poetry run isort .

# Lint code
poetry run flake8 app
poetry run mypy app

# Run all quality checks
poetry run pre-commit run --all-files
```

### Adding New Content
1. **Story Contexts**: Add to `scripts/seed_database.py`
2. **Characters**: Update character data with personality and dialogue
3. **Locations**: Add new locations with descriptions and Pokemon encounters
4. **Story Logic**: Modify LLM prompts in `app/services/llm_service.py`

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Install dependencies (`poetry install`)
4. Set up pre-commit hooks (`poetry run pre-commit install`)
5. Make changes and ensure tests pass (`poetry run pytest`)
6. Format and lint code (`poetry run black . && poetry run flake8 app`)
7. Commit changes (`git commit -m 'Add amazing feature'`)
8. Push to branch (`git push origin feature/amazing-feature`)
9. Open Pull Request

## 🧪 Testing

The project includes comprehensive tests:
- **API Tests**: Test all endpoints and authentication
- **Model Tests**: Validate Pydantic models and anime-style Pokemon
- **Integration Tests**: Test LLM and database integrations
- **Story Tests**: Test story generation and choice processing

Run tests with:
```bash
poetry run pytest
poetry run pytest --cov=app  # With coverage
poetry run pytest -v  # Verbose output
```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🎮 Game Features Roadmap

### Phase 1: Core Game (Current)
- [x] User authentication and profiles
- [x] Basic story generation with LLM
- [x] Choice system with consequences
- [x] Rival relationship tracking
- [x] Game session management
- [x] Anime-style Pokemon system

### Phase 2: Enhanced Gameplay
- [ ] Pokemon encounter mechanics
- [ ] Gym leader story events
- [ ] Team Rocket encounter system
- [ ] Pokemon friendship evolution
- [ ] Enhanced story branching

### Phase 3: Advanced Features
- [ ] Multiple story endings
- [ ] Character relationship system
- [ ] Mini-games and side quests
- [ ] Achievement system expansion
- [ ] Social features

### Phase 4: Content Expansion
- [ ] Johto region expansion
- [ ] Additional anime story arcs
- [ ] Custom trainer creation
- [ ] Community-generated content
- [ ] Mobile app development

## 🐛 Known Issues

- LLM responses may occasionally need formatting fixes
- Qdrant connection might timeout on first startup
- MongoDB indexes need optimization for large datasets

## 📞 Support

For questions or issues:
- Create an issue on GitHub
- Check the documentation
- Review API endpoints at `/docs` when server is running
- Join our Discord community (coming soon)

## 🔗 Useful Links

- [Poetry Documentation](https://python-poetry.org/docs/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Qdrant Documentation](https://qdrant.tech/documentation/)
- [MongoDB Documentation](https://docs.mongodb.com/)

---

**Gotta Code 'Em All!** 🔥⚡🌊🌿

*Built with ❤️ for Pokemon anime fans and developers who believe in the power of friendship and clean code.*
