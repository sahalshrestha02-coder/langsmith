#!/usr/bin/env python3
"""
Test script to verify the Zenith Steels Multi-Agent System
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def check_environment():
    """Check if environment variables are set"""
    print("🔍 Checking Environment Variables...")
    
    gemini_key = os.getenv("GEMINI_API_KEY")
    langsmith_key = os.getenv("LANGCHAIN_API_KEY")
    
    if gemini_key:
        print(f"✓ GEMINI_API_KEY found (length: {len(gemini_key)})")
    else:
        print("✗ GEMINI_API_KEY not found")
        return False
    
    if langsmith_key:
        print(f"✓ LANGCHAIN_API_KEY found (length: {len(langsmith_key)})")
    else:
        print("✗ LANGCHAIN_API_KEY not found")
        return False
    
    print()
    return True


def check_imports():
    """Check if all required packages are installed"""
    print("📦 Checking Package Imports...")
    
    required_packages = {
        'flask': 'Flask',
        'flask_cors': 'Flask-CORS',
        'dotenv': 'python-dotenv',
        'langchain': 'LangChain',
        'langchain_google_genai': 'LangChain Google GenAI',
        'google.generativeai': 'Google Generative AI'
    }
    
    all_good = True
    for package, name in required_packages.items():
        try:
            __import__(package)
            print(f"✓ {name} imported successfully")
        except ImportError:
            print(f"✗ {name} not found - install with: pip install {name.lower().replace('-', '_')}")
            all_good = False
    
    print()
    return all_good


def check_file_structure():
    """Check if all required files exist"""
    print("📁 Checking File Structure...")
    
    required_files = {
        'backend/app.py': 'Backend Flask app',
        'frontend/index.html': 'Frontend HTML',
        'agents/__init__.py': 'Agents package init',
        'agents/base_agent.py': 'Base agent class',
        'agents/follow_up_agent.py': 'Follow-up email agent',
        'agents/sales_report_agent.py': 'Sales report agent',
        'agents/product_spec_agent.py': 'Product spec agent',
        'agents/meeting_prep_agent.py': 'Meeting prep agent',
        'agents/proposal_agent.py': 'Proposal agent',
        'agents/review_deck_agent.py': 'Review deck agent',
        '.env': 'Environment variables',
    }
    
    all_good = True
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    for file_path, description in required_files.items():
        full_path = os.path.join(base_dir, file_path)
        if os.path.exists(full_path):
            print(f"✓ {description} ({file_path})")
        else:
            print(f"✗ {description} NOT FOUND ({file_path})")
            all_good = False
    
    print()
    return all_good


def test_agents():
    """Test if agents can be imported"""
    print("🤖 Testing Agent Imports...")
    
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        
        from agents.follow_up_agent import FollowUpEmailAgent
        from agents.sales_report_agent import WeeklySalesReportAgent
        from agents.product_spec_agent import ProductSpecAgent
        from agents.meeting_prep_agent import ClientMeetingPrepAgent
        from agents.proposal_agent import ProposalQuotationAgent
        from agents.review_deck_agent import MonthlyReviewDeckAgent
        
        print("✓ Follow-up Email Agent imported")
        print("✓ Weekly Sales Report Agent imported")
        print("✓ Product Spec Agent imported")
        print("✓ Meeting Prep Agent imported")
        print("✓ Proposal & Quotation Agent imported")
        print("✓ Monthly Review Deck Agent imported")
        
        print("\n✓ All agents imported successfully!")
        print()
        return True
    except Exception as e:
        print(f"✗ Error importing agents: {str(e)}")
        print()
        return False


def print_next_steps():
    """Print next steps for the user"""
    print("=" * 60)
    print("🚀 Next Steps:")
    print("=" * 60)
    print()
    print("1. Start the Backend Server:")
    print("   cd backend")
    print("   python app.py")
    print()
    print("2. In another terminal, start the Frontend:")
    print("   cd frontend")
    print("   python -m http.server 8000")
    print("   Then visit: http://localhost:8000")
    print()
    print("3. Select an agent from the dashboard and test it!")
    print()


def main():
    """Run all checks"""
    print("=" * 60)
    print("Zenith Steels Multi-Agent Assistant")
    print("System Verification")
    print("=" * 60)
    print()
    
    checks = [
        ("Environment", check_environment),
        ("Imports", check_imports),
        ("File Structure", check_file_structure),
        ("Agents", test_agents),
    ]
    
    results = []
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"✗ Error during {check_name} check: {str(e)}")
            results.append((check_name, False))
    
    print("=" * 60)
    print("Verification Summary:")
    print("=" * 60)
    
    for check_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {check_name}")
    
    print()
    
    all_passed = all(result for _, result in results)
    
    if all_passed:
        print("✓ All checks passed! System is ready to use.")
        print()
        print_next_steps()
        return 0
    else:
        print("✗ Some checks failed. Please fix the issues above.")
        print()
        print("Common fixes:")
        print("- Install dependencies: pip install -r requirements.txt")
        print("- Check that .env file exists with valid API keys")
        print("- Verify all agents files are in the agents/ directory")
        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())
