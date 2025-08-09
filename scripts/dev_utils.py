#!/usr/bin/env python3
"""
Poetry development utilities for Pokemon Kanto Journey Game
"""

import subprocess
import sys
import argparse
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        subprocess.run(command, check=True, shell=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        return False

def format_code():
    """Format code with black and isort"""
    print("🎨 Formatting code...")
    success = True
    success &= run_command("poetry run black .", "Code formatting (black)")
    success &= run_command("poetry run isort .", "Import sorting (isort)")
    return success

def lint_code():
    """Lint code with flake8 and mypy"""
    print("🔍 Linting code...")
    success = True
    success &= run_command("poetry run flake8 app", "Code linting (flake8)")
    success &= run_command("poetry run mypy app", "Type checking (mypy)")
    return success

def run_tests():
    """Run tests with coverage"""
    print("🧪 Running tests...")
    return run_command("poetry run pytest --cov=app --cov-report=html", "Test suite with coverage")

def check_security():
    """Run security checks"""
    print("🔒 Running security checks...")
    try:
        # Add bandit for security checking
        subprocess.run(["poetry", "add", "--group", "dev", "bandit"], check=True)
        return run_command("poetry run bandit -r app", "Security analysis (bandit)")
    except subprocess.CalledProcessError:
        print("⚠️  Could not install or run bandit security checks")
        return False

def update_dependencies():
    """Update dependencies"""
    print("📦 Updating dependencies...")
    return run_command("poetry update", "Dependency updates")

def show_outdated():
    """Show outdated dependencies"""
    print("📊 Checking for outdated dependencies...")
    return run_command("poetry show --outdated", "Outdated dependency check")

def export_requirements():
    """Export requirements.txt for deployment"""
    print("📄 Exporting requirements.txt...")
    return run_command("poetry export -f requirements.txt --output requirements.txt --without-hashes", "Requirements export")

def build_project():
    """Build the project"""
    print("🏗️ Building project...")
    return run_command("poetry build", "Project build")

def clean_cache():
    """Clean Poetry cache"""
    print("🧹 Cleaning Poetry cache...")
    return run_command("poetry cache clear --all pypi", "Cache cleanup")

def setup_dev_environment():
    """Set up complete development environment"""
    print("🛠️ Setting up development environment...")
    success = True
    
    # Install dependencies
    success &= run_command("poetry install", "Installing dependencies")
    
    # Install pre-commit hooks
    success &= run_command("poetry run pre-commit install", "Installing pre-commit hooks")
    
    # Run initial formatting
    success &= format_code()
    
    # Run tests to ensure everything works
    success &= run_tests()
    
    if success:
        print("🎉 Development environment setup complete!")
    else:
        print("❌ Some setup steps failed. Please check the output above.")
    
    return success

def full_check():
    """Run all quality checks"""
    print("🔍 Running full quality check...")
    success = True
    
    success &= format_code()
    success &= lint_code()
    success &= run_tests()
    success &= check_security()
    
    if success:
        print("🎉 All quality checks passed!")
    else:
        print("❌ Some quality checks failed. Please review the output.")
    
    return success

def main():
    """Main function"""
    parser = argparse.ArgumentParser(description="Pokemon Game Development Utilities")
    parser.add_argument("command", choices=[
        "format", "lint", "test", "security", "update", "outdated",
        "export", "build", "clean", "setup", "check", "full"
    ], help="Command to run")
    
    args = parser.parse_args()
    
    commands = {
        "format": format_code,
        "lint": lint_code,
        "test": run_tests,
        "security": check_security,
        "update": update_dependencies,
        "outdated": show_outdated,
        "export": export_requirements,
        "build": build_project,
        "clean": clean_cache,
        "setup": setup_dev_environment,
        "check": full_check,
        "full": full_check
    }
    
    print("🎮 Pokemon Kanto Journey Game - Development Utilities")
    print("=" * 60)
    
    success = commands[args.command]()
    
    if success:
        print("\n✅ Operation completed successfully!")
        sys.exit(0)
    else:
        print("\n❌ Operation failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
