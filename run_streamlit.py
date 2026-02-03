"""
Simple launcher for Streamlit Deep Research Agent
"""

import subprocess
import sys
import os

def check_requirements():
    """Check if required packages are installed"""
    try:
        import streamlit
        import langchain_openai
        import dotenv
        return True
    except ImportError as e:
        print(f"Missing required package: {e}")
        print("Please install requirements:")
        print("pip install -r requirements_streamlit.txt")
        return False

def check_env():
    """Check if .env file exists"""
    if not os.path.exists('.env'):
        print("Warning: .env file not found!")
        print("Please create .env file with:")
        print("OPENAI_API_KEY=your-key-here")
        return False
    return True

def main():
    """Launch Streamlit app"""
    print("🔬 Deep Research Agent - Streamlit Launcher")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        return
    
    # Check environment
    check_env()
    
    # Launch Streamlit
    print("🚀 Launching Streamlit app...")
    print("📱 Open your browser to: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop")
    
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "streamlit_app.py",
            "--server.port", "8501",
            "--server.address", "localhost"
        ])
    except KeyboardInterrupt:
        print("\n👋 Streamlit app stopped")

if __name__ == "__main__":
    main()