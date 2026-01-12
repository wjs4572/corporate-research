#!/usr/bin/env python
"""
Setup script for corporate-research project.
Run this after cloning the repository to set up the environment.
"""

import subprocess
import sys
import os
from pathlib import Path

def main():
    print("Setting up corporate-research project...")
    
    # Check if virtual environment exists
    venv_path = Path(".venv")
    if not venv_path.exists():
        print("\n1. Creating virtual environment...")
        subprocess.run([sys.executable, "-m", "venv", ".venv"], check=True)
        print("   ✓ Virtual environment created")
    else:
        print("\n1. Virtual environment already exists")
    
    # Determine the python executable in venv
    if sys.platform == "win32":
        python_exe = venv_path / "Scripts" / "python.exe"
        pip_exe = venv_path / "Scripts" / "pip.exe"
    else:
        python_exe = venv_path / "bin" / "python"
        pip_exe = venv_path / "bin" / "pip"
    
    # Install openai-docx-generator in editable mode
    print("\n2. Installing openai-docx-generator package...")
    subprocess.run([str(pip_exe), "install", "-e", "./openai-docx-generator"], check=True)
    print("   ✓ openai-docx-generator installed")
    
    # Check for .env file
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if not env_file.exists():
        print("\n3. Setting up .env file...")
        if env_example.exists():
            import shutil
            shutil.copy(env_example, env_file)
            print("   ✓ .env file created from .env.example")
            print("   ⚠ Please edit .env and add your OPENAIDOCXGENERATOR_API_KEY")
        else:
            with open(env_file, "w") as f:
                f.write("# OpenAI API Key for the document generator\n")
                f.write("OPENAIDOCXGENERATOR_API_KEY=your_api_key_here\n")
            print("   ✓ .env file created")
            print("   ⚠ Please edit .env and add your OPENAIDOCXGENERATOR_API_KEY")
    else:
        print("\n3. .env file already exists")
    
    # Create output and logs directories
    print("\n4. Creating output directories...")
    Path("out").mkdir(exist_ok=True)
    Path("logs").mkdir(exist_ok=True)
    print("   ✓ Directories created")
    
    print("\n" + "="*60)
    print("Setup complete! 🎉")
    print("="*60)
    print("\nNext steps:")
    print("1. Edit .env file and add your OpenAI API key")
    print("2. Activate the virtual environment:")
    if sys.platform == "win32":
        print("   .venv\\Scripts\\Activate.ps1  (PowerShell)")
        print("   .venv\\Scripts\\activate.bat  (CMD)")
    else:
        print("   source .venv/bin/activate")
    print("3. Run a report:")
    print('   python cli.py --company "Apple" --template corporateReport-Templatev3.pgsql')
    print("")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        sys.exit(1)
