#!/usr/bin/env python3
"""
Smart Document Analyzer - Launcher Script
Easily launch CLI, Web, or GUI interface
"""

import sys
import subprocess
import os
from pathlib import Path


def main():
    print("\n" + "="*60)
    print("🚀 Smart Document Analyzer - Launcher")
    print("="*60)
    print("\nSelect interface to launch:\n")
    print("1. 🖥️  Desktop GUI (Recommended for beginners)")
    print("2. 🌐 Web Dashboard (Modern browser interface)")
    print("3. 💻 Command Line (Advanced users)")
    print("4. 🎓 Run Examples")
    print("5. 📸 Generate Sample Images")
    print("0. Exit")
    print("\n" + "="*60)
    
    choice = input("\nEnter your choice (0-5): ").strip()
    
    if choice == '1':
        launch_gui()
    elif choice == '2':
        launch_web()
    elif choice == '3':
        launch_cli()
    elif choice == '4':
        launch_examples()
    elif choice == '5':
        generate_samples()
    elif choice == '0':
        print("\nGoodbye! 👋")
        sys.exit(0)
    else:
        print("\n❌ Invalid choice. Please try again.")
        main()


def launch_gui():
    """Launch the desktop GUI"""
    print("\n🖥️  Launching Desktop GUI...\n")
    try:
        subprocess.run([sys.executable, 'gui_app.py'], check=True)
    except FileNotFoundError:
        print("❌ Error: gui_app.py not found")
    except KeyboardInterrupt:
        print("\n\n👋 GUI closed. Returning to menu...")
        main()
    except Exception as e:
        print(f"❌ Error launching GUI: {e}")
        print("\nMake sure you have installed all dependencies:")
        print("  pip install -r requirements.txt")


def launch_web():
    """Launch the web dashboard"""
    print("\n🌐 Launching Web Dashboard...\n")
    print("📍 Access the dashboard at: http://localhost:5000")
    print("Press Ctrl+C to stop the server\n")
    
    try:
        subprocess.run([sys.executable, 'web_app.py'], check=True)
    except FileNotFoundError:
        print("❌ Error: web_app.py not found")
    except KeyboardInterrupt:
        print("\n\n👋 Server stopped. Returning to menu...")
        main()
    except Exception as e:
        print(f"❌ Error launching web server: {e}")
        print("\nMake sure you have Flask installed:")
        print("  pip install Flask Flask-CORS")


def launch_cli():
    """Launch the CLI interface"""
    print("\n💻 Command Line Interface\n")
    print("Usage examples:")
    print("  python main.py -i document.jpg -o output/")
    print("  python main.py -b /path/to/images/ -o output/")
    print("  python main.py --help\n")
    
    # Run with --help to show options
    try:
        subprocess.run([sys.executable, 'main.py', '--help'], check=True)
        
        print("\n" + "="*60)
        print("Run your command now, or press Ctrl+C to return to menu\n")
        
        while True:
            cmd = input("Enter command: ").strip()
            if cmd:
                subprocess.run([sys.executable, 'main.py'] + cmd.split())
    
    except KeyboardInterrupt:
        print("\n\n👋 Returning to menu...")
        main()


def launch_examples():
    """Run example scripts"""
    print("\n🎓 Running Examples...\n")
    try:
        subprocess.run([sys.executable, 'example_usage.py'], check=True)
        print("\n" + "="*60)
        print("Examples completed!")
        print("Check the 'output/' folder to see generated reports")
        print("="*60 + "\n")
        main()
    except FileNotFoundError:
        print("❌ Error: example_usage.py not found")
    except Exception as e:
        print(f"❌ Error running examples: {e}")


def generate_samples():
    """Generate sample images"""
    print("\n📸 Generating Sample Images...\n")
    try:
        subprocess.run([sys.executable, 'generate_samples.py'], check=True)
        print("\n" + "="*60)
        print("Sample images generated!")
        print("Check the 'sample_images/' folder")
        print("="*60 + "\n")
        main()
    except FileNotFoundError:
        print("❌ Error: generate_samples.py not found")
    except Exception as e:
        print(f"❌ Error generating samples: {e}")


def check_dependencies():
    """Check if required packages are installed"""
    required = ['pytesseract', 'cv2', 'PIL', 'spacy']
    missing = []
    
    for package in required:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    if missing:
        print("\n⚠️  Missing dependencies:")
        for pkg in missing:
            print(f"  - {pkg}")
        print("\nInstall them with:")
        print("  pip install -r requirements.txt")
        return False
    return True


if __name__ == '__main__':
    # Change to script directory
    os.chdir(Path(__file__).parent)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Run launcher
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!")
        sys.exit(0)
