import argparse
import sys
from gui import VoxTTS
from audio_player import AudioPlayer
from words import ALL_WORDS

def create_parser():
    parser = argparse.ArgumentParser(description='vox tts - half life voice synthesis')
    
    parser.add_argument('-ng', '--nogui', action='store_true', 
                       help='run in cli mode without gui')
    parser.add_argument('-v', '--volume', type=int, default=70, 
                       help='volume level (0-100, default: 70)')
    parser.add_argument('-ws', '--wordspacing', type=int, default=100,
                       help='word spacing in milliseconds (0-500, default: 100)')
    parser.add_argument('-s', '--save', type=str,
                       help='save audio to file (mp3 format)')
    parser.add_argument('-wl', '--wordlist', action='store_true',
                       help='print available words and exit')
    parser.add_argument('words', nargs='*', 
                       help='words to speak')
    
    return parser

def print_wordlist():
    print("available words:")
    print("================")
    for i, word in enumerate(ALL_WORDS, 1):
        print(f"{word:15}", end="")
        if i % 5 == 0:
            print()
    if len(ALL_WORDS) % 5 != 0:
        print()
    print(f"\ntotal: {len(ALL_WORDS)} words")

def validate_words(words):
    invalid_words = [word for word in words if word.lower() not in ALL_WORDS]
    if invalid_words:
        print(f"error: invalid words: {', '.join(invalid_words)}")
        print("use --wordlist to see available words")
        return False
    return True

def run_cli(args):
    if not args.words:
        print("error: no words provided")
        print("usage: python main.py --nogui [options] word1 word2 ...")
        return 1
    
    if not validate_words(args.words):
        return 1
    
    volume = max(0, min(100, args.volume)) / 100.0
    spacing = max(0, min(500, args.wordspacing))
    
    player = AudioPlayer()
    player.set_volume(volume)
    player.set_word_spacing(spacing)
    
    text = " ".join(args.words)
    
    if args.save:
        print(f"saving to: {args.save}")
        # todo: implement audio file saving
        print("note: audio saving not yet implemented")
    
    player.play_text(text)
    return 0

if __name__ == "__main__":
    parser = create_parser()
    args = parser.parse_args()
    
    if args.wordlist:
        print_wordlist()
        sys.exit(0)
    
    if args.nogui:
        sys.exit(run_cli(args))
    else:
        app = VoxTTS()
        app.run()