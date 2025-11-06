# updated_setup_mfa.py
import os
import subprocess
import sys
from pathlib import Path

def get_mfa_python():
    """Get the correct Python executable for MFA"""
    # Try conda environment first
    try:
        result = subprocess.run([
            "conda", "run", "-n", "mfa_py311", "python", "--version"
        ], capture_output=True, text=True)
        if result.returncode == 0:
            return ["conda", "run", "-n", "mfa_py311", "python"]
    except:
        pass
    
    # Try virtual environment
    if sys.platform == "win32":
        venv_python = Path("mfa_venv/Scripts/python.exe")
    else:
        venv_python = Path("mfa_venv/bin/python")
    
    if venv_python.exists():
        return [str(venv_python)]
    
    # Fallback to system Python (not recommended for MFA)
    return ["python"]

def run_with_compatible_python(script_name):
    """Run a script with compatible Python environment"""
    python_cmd = get_mfa_python()
    cmd = python_cmd + [script_name]
    
    print(f"Running with compatible Python: {' '.join(cmd)}")
    result = subprocess.run(cmd)
    return result.returncode == 0

class MFASetup:
    def __init__(self):
        self.project_dir = Path.cwd()
        self.python_cmd = get_mfa_python()
    
    def run_mfa_command(self, cmd):
        """Run MFA command with correct Python environment"""
        if self.python_cmd[0] == "conda":
            # Use conda run for conda environment
            full_cmd = ["conda", "run", "-n", "mfa_py311"] + cmd
        else:
            # Use direct command for venv or system
            full_cmd = cmd
        
        return subprocess.run(full_cmd, capture_output=True, text=True)
    
    def install_and_setup(self):
        """Complete MFA setup with compatible Python"""
        print("Setting up MFA with compatible Python version...")
        
        # Check MFA installation
        result = self.run_mfa_command(["mfa", "--version"])
        
        if result.returncode == 0:
            print(f"✓ MFA found: {result.stdout.strip()}")
            
            # Download models
            self.download_models()
            return True
        else:
            print("❌ MFA not found. Run environment setup first.")
            return False
    
    def download_models(self):
        """Download MFA models with compatible environment"""
        models = [
            ["mfa", "models", "download", "dictionary", "english_us_arpa"],
            ["mfa", "models", "download", "acoustic", "english_us_arpa"]
        ]
        
        for cmd in models:
            result = self.run_mfa_command(cmd)
            if result.returncode == 0:
                print(f"✓ Downloaded {cmd[4]}")
            else:
                print(f"❌ Failed to download {cmd[4]}: {result.stderr}")

def main():
    print("=== MFA Setup with Compatible Python ===")
    
    setup = MFASetup()
    
    if setup.install_and_setup():
        print("\n✅ MFA setup complete!")
        print("\nNext steps:")
        print("1. Place audio files in data/wav/")
        print("2. Place transcripts in data/transcripts/")
        print("3. Run alignment with compatible Python")
    else:
        print("\n❌ Setup failed. Install compatible Python environment first.")
        print("Run one of these first:")
        print("- python fix_python_version.py")
        print("- python alternative_mfa_setup.py")

if __name__ == "__main__":
    main()
