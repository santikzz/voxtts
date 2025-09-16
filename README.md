![voxtts](/banner.png)

A simple text-to-speech application using authentic Half-Life VOX sounds.

## Features

- **GUI Mode**: User-friendly interface with predictive text input
- **CLI Mode**: Command-line interface for scripting and automation
- **Audio Controls**: Volume adjustment and word spacing customization

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/santikzz/voxtts.git
   cd vox-tts
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### GUI Mode (Default)

Launch the graphical interface:

```bash
python main.py
```

**Features:**
- Type words in the text field
- Click suggested words for quick input
- Adjust volume (0-100%) and word spacing (0-500ms)
- Browse and search all available words
- Play, stop, and clear controls

### CLI Mode

Run from command line without GUI:

```bash
python main.py --nogui hello world
```

**Available Options:**

| Flag | Description | Example |
|------|-------------|---------|
| `-ng, --nogui` | Run in CLI mode | `--nogui` |
| `-v, --volume` | Volume level (0-100) | `--volume 75` |
| `-ws, --wordspacing` | Word spacing in ms (0-500) | `--wordspacing 200` |
| `-s, --save` | Save to audio file | `--save output.mp3` |
| `-wl, --wordlist` | Show available words | `--wordlist` |
| `-h, --help` | Show help message | `--help` |

**Examples:**

```bash
# Basic usage
python main.py -ng hello world

# Custom volume and spacing
python main.py -ng -v 45 -ws 200 attention personnel

# List all available words
python main.py --wordlist

# Show help
python main.py --help
```

## Requirements

- Python 3.7+
- pygame 2.6.0+

---

*"Welcome to the Black Mesa research facility."*