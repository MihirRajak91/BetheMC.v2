#!/usr/bin/env python3
"""
Poetry-based startup script for Pokemon Kanto Journey Game
This script helps set up and run the development environment using Poetry
"""

import subprocess
import sys
import os
import shutil
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python version: {sys.version}")

def check_poetry_installation():
    """Check if Poetry is installed"""
    if not shutil.which("poetry"):
        print("❌ Poetry is not installed")
        print("📦 Installing Poetry...")
        try:
            # Install Poetry using the official installer
            subprocess.run([
                sys.executable, "-m", "pip", "install", "poetry"
            ], check=True)
            print("✅ Poetry installed successfully")
        except subprocess.CalledProcessError:
            print("❌ Failed to install Poetry automatically")
            print("Please install Poetry manually: https://python-poetry.org/docs/#installation")
            sys.exit(1)
    else:
        print("✅ Poetry is available")

def check_dependencies():
    """Check if required system dependencies are available"""
    dependencies = ["git"]
    missing = []
    
    for dep in dependencies:
        if not shutil.which(dep):
            missing.append(dep)
    
    if missing:
        print(f"❌ Missing dependencies: {', '.join(missing)}")
        print("Please install the missing dependencies and try again")
        sys.exit(1)
    
    print("✅ System dependencies check passed")

def setup_poetry_environment():
    """Set up Poetry virtual environment and install dependencies"""
    try:
        print("📦 Setting up Poetry environment...")
        
        # Configure Poetry to create virtual environment in project directory
        subprocess.run([
            "poetry", "config", "virtualenvs.in-project", "true"
        ], check=True)
        
        # Install dependencies
        print("📦 Installing dependencies with Poetry...")
        subprocess.run(["poetry", "install"], check=True)
        
        print("✅ Poetry environment setup complete")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to setup Poetry environment: {e}")
        sys.exit(1)

def setup_environment():
    """Set up environment file"""
    env_example = Path(".env.example")
    env_file = Path(".env")
    
    if not env_file.exists():
        if env_example.exists():
            shutil.copy(env_example, env_file)
            print("✅ Created .env file from template")
            print("⚠️  Please edit .env file with your API keys and configuration")
        else:
            print("❌ .env.example file not found")
            sys.exit(1)
    else:
        print("✅ .env file already exists")

def setup_pre_commit():
    """Set up pre-commit hooks for code quality"""
    try:
        print("🔧 Setting up pre-commit hooks...")
        subprocess.run(["poetry", "run", "pre-commit", "install"], check=True)
        print("✅ Pre-commit hooks installed")
    except subprocess.CalledProcessError:
        print("⚠️  Failed to setup pre-commit hooks (optional)")

def check_services():
    """Check if required services are running"""
    print("\n🔍 Checking required services...")
    
    # Check MongoDB
    try:
        result = subprocess.run([
            "poetry", "run", "python", "-c", 
            "import pymongo; client = pymongo.MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=2000); client.server_info(); print('MongoDB OK')"
        ], capture_output=True, text=True, timeout=5)
        
        if result.returncode == 0:
            print("✅ MongoDB is running")
        else:
            print("❌ MongoDB is not running or not accessible")
            print("   Please start MongoDB service")
    except Exception:
        print("❌ MongoDB is not running or not accessible")
        print("   Please start MongoDB service")
    
    # Check Qdrant
    try:
        result = subprocess.run([
            "poetry", "run", "python", "-c",
            "import requests; response = requests.get('http://localhost:6333/collections', timeout=5); print('Qdrant OK' if response.status_code == 200 else 'Qdrant Error')"
        ], capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0 and "Qdrant OK" in result.stdout:
            print("✅ Qdrant is running")
        else:
            print("❌ Qdrant is not running or not accessible")
            print("   Please start Qdrant service: docker run -p 6333:6333 qdrant/qdrant")
    except Exception:
        print("❌ Qdrant is not running or not accessible")
        print("   Please start Qdrant service: docker run -p 6333:6333 qdrant/qdrant")

def run_development_server():
    """Run the development server"""
    try:
        print("\n🚀 Starting development server with Poetry...")
        subprocess.run([
            "poetry", "run", "uvicorn", "main:app", 
            "--reload", "--host", "0.0.0.0", "--port", "8000"
        ], check=True)
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to start server: {e}")

def seed_database():
    """Seed the database with initial data"""
    try:
        print("\n🌱 Seeding database with initial data...")
        subprocess.run([
            "poetry", "run", "python", "scripts/seed_database.py"
        ], check=True)
        print("✅ Database seeded successfully")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to seed database: {e}")

def run_tests():
    """Run the test suite"""
    try:
        print("\n🧪 Running tests with Poetry...")
        subprocess.run(["poetry", "run", "pytest"], check=True)
        print("✅ All tests passed")
    except subprocess.CalledProcessError as e:
        print(f"❌ Tests failed: {e}")

def format_code():
    """Format code with black and isort"""
    try:
        print("\n🎨 Formatting code...")
        subprocess.run(["poetry", "run", "black", "."], check=True)
        subprocess.run(["poetry", "run", "isort", "."], check=True)
        print("✅ Code formatted successfully")
    except subprocess.CalledProcessError as e:
        print(f"❌ Code formatting failed: {e}")

def lint_code():
    """Lint code with flake8 and mypy"""
    try:
        print("\n🔍 Linting code...")
        subprocess.run(["poetry", "run", "flake8", "app"], check=True)
        subprocess.run(["poetry", "run", "mypy", "app"], check=True)
        print("✅ Code linting passed")
    except subprocess.CalledProcessError as e:
        print(f"⚠️  Linting issues found: {e}")

def show_poetry_commands():
    """Show useful Poetry commands"""
    print("\n📚 Useful Poetry commands:")
    print("=" * 50)
    print("poetry run uvicorn main:app --reload    # Start development server")
    print("poetry run python scripts/seed_database.py    # Seed database")
    print("poetry run pytest                       # Run tests")
    print("poetry run black .                      # Format code")
    print("poetry run isort .                      # Sort imports")
    print("poetry run flake8 app                   # Lint code")
    print("poetry run mypy app                     # Type checking")
    print("poetry add <package>                    # Add new dependency")
    print("poetry add --group dev <package>        # Add dev dependency")
    print("poetry shell                            # Activate virtual environment")
    print("poetry show --tree                      # Show dependency tree")
    print("=" * 50)

def main():
    """Main setup function"""
    print("🎮 Pokemon Kanto Journey Game - Poetry Setup & Run")
    print("=" * 60)
    
    # Check system requirements
    check_python_version()
    check_poetry_installation()
    check_dependencies()
    
    # Setup Poetry environment
    setup_poetry_environment()
    setup_environment()
    setup_pre_commit()
    
    # Check services
    check_services()
    
    # Ask user what to do
    print("\n" + "=" * 60)
    print("Setup complete! What would you like to do?")
    print("1. Seed database with initial data")
    print("2. Run development server")
    print("3. Seed database AND run server")
    print("4. Run tests")
    print("5. Format code (Black + isort)")
    print("6. Lint code (flake8 + mypy)")
    print("7. Show Poetry commands")
    print("8. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-8): ").strip()
        
        if choice == "1":
            seed_database()
            break
        elif choice == "2":
            run_development_server()
            break
        elif choice == "3":
            seed_database()
            input("\nPress Enter to start the server...")
            run_development_server()
            break
        elif choice == "4":
            run_tests()
            break
        elif choice == "5":
            format_code()
            break
        elif choice == "6":
            lint_code()
            break
        elif choice == "7":
            show_poetry_commands()
            break
        elif choice == "8":
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please enter 1-8.")

if __name__ == "__main__":
    main()
