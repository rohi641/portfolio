#!/usr/bin/env python3
"""
Setup script for portfolio project
Run: python setup.py
"""

import os
import subprocess
import sys
from pathlib import Path
from typing import Optional, Dict, Any
import logging


class SetupConfig:
    """Configuration for the setup process"""

    def __init__(self):
        self.project_root = Path(__file__).parent
        self.required_python_version = (3, 9)
        self.venv_name = "venv"
        self.requirements_file = "requirements.txt"

    @property
    def venv_path(self) -> Path:
        return self.project_root / self.venv_name

    @property
    def requirements_path(self) -> Path:
        return self.project_root / self.requirements_file


class CommandRunner:
    """Handles command execution with error handling"""

    def __init__(self):
        self.logger = logging.getLogger(__name__)

    def run_command(self, cmd: str, description: str, cwd: Optional[Path] = None) -> bool:
        """
        Run a shell command with error handling

        Args:
            cmd: Command to execute
            description: Human-readable description
            cwd: Working directory for command

        Returns:
            True if successful, False otherwise
        """
        print(f"\n📦 {description}...")

        try:
            result = subprocess.run(
                cmd,
                shell=True,
                check=True,
                capture_output=True,
                text=True,
                cwd=cwd or Path.cwd()
            )
            print(f"✅ {description} completed")
            self.logger.info(f"Command completed: {description}")
            return True
        except subprocess.CalledProcessError as e:
            print(f"❌ {description} failed")
            print(f"Error: {e.stderr}")
            self.logger.error(f"Command failed: {description} - {e.stderr}")
            return False


class EnvironmentManager:
    """Manages Python environment setup"""

    def __init__(self, config: SetupConfig, runner: CommandRunner):
        self.config = config
        self.runner = runner
        self.logger = logging.getLogger(__name__)

    def check_python_version(self) -> bool:
        """Check if Python version meets requirements"""
        current_version = sys.version_info
        required_version = self.config.required_python_version

        if current_version < required_version:
            print(f"❌ Python {required_version[0]}.{required_version[1]}+ required. "
                  f"You have {current_version.major}.{current_version.minor}")
            return False

        print(f"✓ Python {current_version.major}.{current_version.minor}")
        return True

    def create_virtual_environment(self) -> bool:
        """Create virtual environment if it doesn't exist"""
        if self.config.venv_path.exists():
            print(f"✓ Virtual environment already exists at {self.config.venv_path}")
            return True

        return self.runner.run_command(
            f"python -m venv {self.config.venv_name}",
            "Creating virtual environment"
        )

    def get_venv_paths(self) -> Dict[str, str]:
        """Get paths for virtual environment executables"""
        if sys.platform == "win32":
            return {
                'activate': str(self.config.venv_path / "Scripts" / "activate.bat"),
                'pip': str(self.config.venv_path / "Scripts" / "pip"),
                'python': str(self.config.venv_path / "Scripts" / "python")
            }
        else:
            return {
                'activate': f"source {self.config.venv_path / 'bin' / 'activate'}",
                'pip': str(self.config.venv_path / "bin" / "pip"),
                'python': str(self.config.venv_path / "bin" / "python")
            }

    def install_dependencies(self) -> bool:
        """Install Python dependencies"""
        venv_paths = self.get_venv_paths()

        # Upgrade pip first
        if not self.runner.run_command(
            f"{venv_paths['pip']} install --upgrade pip setuptools wheel",
            "Upgrading pip and build tools"
        ):
            return False

        # Install requirements
        if not self.runner.run_command(
            f"{venv_paths['pip']} install -r {self.config.requirements_file}",
            "Installing project dependencies"
        ):
            print("⚠️  Some dependencies may not have installed correctly")
            return False

        return True


class SetupManager:
    """Main setup orchestrator"""

    def __init__(self):
        self.config = SetupConfig()
        self.runner = CommandRunner()
        self.env_manager = EnvironmentManager(self.config, self.runner)
        self.logger = logging.getLogger(__name__)

        # Configure logging
        logging.basicConfig(level=logging.INFO)

    def run_setup(self) -> bool:
        """Run the complete setup process"""
        print("🚀 Portfolio Project Setup\n")

        # Check Python version
        if not self.env_manager.check_python_version():
            return False

        # Create virtual environment
        if not self.env_manager.create_virtual_environment():
            return False

        # Install dependencies
        if not self.env_manager.install_dependencies():
            return False

        self.display_success_message()
        return True

    def display_success_message(self):
        """Display setup completion message with next steps"""
        venv_paths = self.env_manager.get_venv_paths()

        print("\n" + "="*50)
        print("✨ Setup Complete!\n")
        print("Next steps:")
        print("1. Activate virtual environment:")
        if sys.platform == "win32":
            print(f"   .\\{self.config.venv_name}\\Scripts\\activate")
        else:
            print(f"   source {self.config.venv_name}/bin/activate")
        print("\n2. Preview the website:")
        print("   quarto preview\n")
        print("3. Run a Shiny app (in another terminal):")
        print("   cd shiny-apps/data-explorer")
        print("   shiny run app.py\n")
        print("4. Deploy to Posit Cloud:")
        print("   See DEPLOYMENT.md for instructions\n")


def main():
    """Main entry point"""
    setup_manager = SetupManager()
    success = setup_manager.run_setup()

    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()
