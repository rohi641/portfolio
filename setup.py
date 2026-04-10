#!/usr/bin/env python3
"""
Setup script for portfolio project
Run: python setup.py
"""

import os
import subprocess
import sys
from pathlib import Path

def run_command(cmd, description):
    """Run a shell command with error handling"""
    print(f"\n📦 {description}...")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed")
        print(f"Error: {e.stderr}")
        return False

def main():
    print("🚀 Portfolio Project Setup\n")
    
    project_root = Path(__file__).parent
    
    # Check Python version
    if sys.version_info < (3, 9):
        print(f"❌ Python 3.9+ required. You have {sys.version_info.major}.{sys.version_info.minor}")
        sys.exit(1)
    
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor}")
    
    # Create virtual environment if it doesn't exist
    venv_path = project_root / "venv"
    if not venv_path.exists():
        if not run_command(f"python -m venv venv", "Creating virtual environment"):
            sys.exit(1)
    else:
        print(f"✓ Virtual environment already exists at {venv_path}")
    
    # Activate environment and install dependencies
    if sys.platform == "win32":
        activate_cmd = str(venv_path / "Scripts" / "activate.bat")
        pip_cmd = str(venv_path / "Scripts" / "pip")
    else:
        activate_cmd = f"source {venv_path / 'bin' / 'activate'}"
        pip_cmd = str(venv_path / "bin" / "pip")
    
    # Install requirements
    if not run_command(f"{pip_cmd} install --upgrade pip setuptools wheel", "Upgrading pip"):
        pass  # Don't fail, continue anyway
    
    if not run_command(f"{pip_cmd} install -r requirements.txt", "Installing dependencies"):
        print("⚠️  Some dependencies may not have installed correctly")
    
    print("\n" + "="*50)
    print("✨ Setup Complete!\n")
    print("Next steps:")
    print("1. Activate virtual environment:")
    if sys.platform == "win32":
        print(f"   .\\venv\\Scripts\\activate")
    else:
        print(f"   source venv/bin/activate")
    print("\n2. Preview the website:")
    print("   quarto preview\n")
    print("3. Run a Shiny app (in another terminal):")
    print("   cd shiny-apps/data-explorer")
    print("   shiny run app.py\n")
    print("4. Deploy to Posit Cloud:")
    print("   See DEPLOYMENT.md for instructions\n")

if __name__ == "__main__":
    main()
