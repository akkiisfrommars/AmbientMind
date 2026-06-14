import argparse
from soundscape_generator.core import SoundscapeGenerator

def main():
    parser = argparse.ArgumentParser(description="AI-Powered Ambient Soundscape Generator.")
    parser.add_argument('--palette', type=str, default='nature', help='Sound palette (e.g., nature, abstract, tech)')
    parser.add_argument('--intensity', type=float, default=0.5, help='Sound intensity (0.0 to 1.0)')
    parser.add_argument('--complexity', type=float, default=0.5, help='Sound complexity (0.0 to 1.0)')
    parser.add_argument('--command', type=str, default='start', choices=['start', 'stop', 'update'], help='Command to execute (start, stop, update)')
    parser.add_argument('--new_palette', type=str, help='New palette for update command')
    parser.add_argument('--new_intensity', type=float, help='New intensity for update command')
    parser.add_argument('--new_complexity', type=float, help='New complexity for update command')

    args = parser.parse_args()

    generator = SoundscapeGenerator()

    if args.command == 'start':
        generator.update_parameters(palette=args.palette, intensity=args.intensity, complexity=args.complexity)
        generator.start()
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            generator.stop()
            print("Exiting.")
    elif args.command == 'stop':
        # To stop, we need a way to signal the running process. 
        # For this simple CLI, we'll assume it's running and try to stop.
        # A more robust solution would involve inter-process communication or a daemon.
        # For now, we'll just print a message and rely on KeyboardInterrupt to stop.
        print("To stop the generator, press Ctrl+C in the terminal where it's running.")
        print("If it's not running, this command does nothing.")
    elif args.command == 'update':
        print("Note: To update parameters, the generator must be running. This CLI starts a new instance.")
        print("For live updates, run 'start' first, then run 'update' in a separate terminal if needed.")
        generator.update_parameters(palette=args.new_palette, intensity=args.new_intensity, complexity=args.new_complexity)
        # This CLI doesn't manage a persistent process, so 'update' is tricky.
        # A real-world app would need a way to communicate with a running instance.
        # For this example, we'll just show how parameters *would* be updated.
        print("Parameters would be updated if a generator process was running and listening.")

if __name__ == "__main__":
    main()
