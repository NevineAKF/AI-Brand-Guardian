"""
Verify all dependencies are installed correctly.
"""

import sys

def check_import(module_name, package_name=None):
    """Check if a module can be imported."""
    package = package_name or module_name
    try:
        __import__(module_name)
        print(f"✅ {package}: OK")
        return True
    except ImportError as e:
        print(f"❌ {package}: FAILED - {e}")
        return False

def main():
    print("=" * 60)
    print("🔍 VERIFYING DEPENDENCIES")
    print("=" * 60)
    
    checks = [
        # Core
        ("flask", "Flask"),
        ("flask_cors", "Flask-CORS"),
        ("flask_limiter", "Flask-Limiter"),
        ("gunicorn", "Gunicorn"),
        
        # Security
        ("bleach", "Bleach"),
        
        # AI/LLM
        ("anthropic", "Anthropic"),
        ("google.generativeai", "Google Generative AI"),
        ("openai", "OpenAI"),
        ("crewai", "CrewAI"),
        
        # Observability
        ("langfuse", "Langfuse"),
        
        # Vector Store
        ("faiss", "FAISS"),
        
        # Web
        ("requests", "Requests"),
        ("bs4", "BeautifulSoup4"),
        
        # Config
        ("dotenv", "Python-dotenv"),
        ("boto3", "Boto3"),
        
        # Data
        ("pydantic", "Pydantic"),
        
        # Testing
        ("pytest", "Pytest"),
        
        # Dev Tools (optional)
        ("black", "Black"),
    ]
    
    passed = 0
    failed = 0
    
    for module, package in checks:
        if check_import(module, package):
            passed += 1
        else:
            failed += 1
    
    print("=" * 60)
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print("=" * 60)
    
    if failed > 0:
        print("\n⚠️  Some dependencies are missing!")
        print("Run: pip install -r requirements.txt")
        sys.exit(1)
    else:
        print("\n🎉 All dependencies installed successfully!")
        sys.exit(0)

if __name__ == "__main__":
    main()