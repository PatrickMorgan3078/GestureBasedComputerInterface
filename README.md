# Gesture Based Computer Interface

This is a Gesture Based Computer Interface Web App programmed in Python that allows you to control your computer using hand gestures.

## Quick Setup

### Option 1: Automatic Setup (Recommended)
Run the setup script to automatically install dependencies, create required directories, and optionally start the application:

```bash
python setup.py
```

To install and immediately start the application:
```bash
python setup.py --run
```

### Option 2: Manual Setup
1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create required directories:
   ```bash
   mkdir screenshots logs
   ```

3. Run the application:
   ```bash
   python VirtualMouse.py
   ```

## Setup Script Options

The `setup.py` script supports the following options:
- `--run` or `-r`: Start the application immediately after setup
- `--skip-deps`: Skip dependency installation (useful if dependencies are already installed)
- `--help`: Show all available options

## Requirements

- Python 3.6 or higher
- All dependencies listed in `requirements.txt` (automatically installed by setup script)

## Usage

After setup, run the main application:
```bash
python VirtualMouse.py
```

## Directory Structure

The application will create the following directories:
- `screenshots/`: For storing screenshot captures
- `logs/`: For application logs
