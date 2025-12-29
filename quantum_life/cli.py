"""
Quantum Game of Life - Command Line Interface
==============================================

Run the quantum simulation from the terminal!

Usage:
    quantum-life              # Interactive demo
    quantum-life --random     # Random initial state
    quantum-life --glider     # Classic glider pattern
    quantum-life --phi        # φ●◑∞ life force pattern
"""

import argparse
import time
import os
import sys

from .core import QuantumGrid, CellState


def clear_screen():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def run_simulation(grid: QuantumGrid, generations: int = 100, 
                   delay: float = 0.3, quantum_mode: bool = True):
    """
    Run the simulation with animation.
    
    Args:
        grid: The quantum grid to simulate
        generations: Maximum generations to run
        delay: Delay between generations in seconds
        quantum_mode: Use quantum observation rules
    """
    import select
    import sys
    
    try:
        for gen in range(generations):
            clear_screen()
            print("🌊✨ Quantum Game of Life ✨🌊")
            print(f"Mode: {'QUANTUM' if quantum_mode else 'CLASSICAL'}")
            print()
            print(grid.display())
            print()
            print(f"Alive: {grid.count_alive()} cells")
            print()
            print("Keys: [r]andomize [p]hi pattern [c]lassical/quantum | Ctrl+C to stop")
            
            # Check for keyboard input (non-blocking on Unix)
            if sys.stdin in select.select([sys.stdin], [], [], delay)[0]:
                key = sys.stdin.read(1).lower()
                if key == 'r':
                    grid.randomize(density=0.25, use_superposition=quantum_mode)
                elif key == 'p':
                    # Add phi pattern at center
                    grid.add_phi_pattern(grid.width // 2, grid.height // 2)
                elif key == 'c':
                    quantum_mode = not quantum_mode
            else:
                time.sleep(0)  # Already waited in select
            
            grid.step(quantum_mode=quantum_mode)
            
            # Check for extinction
            if grid.count_alive() == 0:
                print("💀 All cells collapsed! The observation killed them all.")
                break
                
    except KeyboardInterrupt:
        print("\n\n💜 Simulation paused. The quantum dance awaits...")


def interactive_mode(grid: QuantumGrid, quantum_mode: bool = True):
    """
    Run in interactive step-by-step mode.
    """
    print("🌊✨ Quantum Game of Life - Interactive Mode ✨🌊")
    print()
    print("Commands:")
    print("  [Enter]  - Next generation")
    print("  q        - Quit")
    print("  r        - Randomize grid")
    print("  g X Y    - Add glider at position")
    print("  p X Y    - Add φ●◑∞ pattern at position")
    print("  c        - Toggle classical/quantum mode")
    print()
    
    while True:
        print(grid.display())
        print(f"\nAlive: {grid.count_alive()} | Mode: {'QUANTUM' if quantum_mode else 'CLASSICAL'}")
        
        try:
            cmd = input("\n> ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            break
        
        if cmd == 'q':
            break
        elif cmd == '':
            grid.step(quantum_mode=quantum_mode)
        elif cmd == 'r':
            grid.randomize(density=0.25, use_superposition=quantum_mode)
            print("Grid randomized!")
        elif cmd == 'c':
            quantum_mode = not quantum_mode
            print(f"Switched to {'QUANTUM' if quantum_mode else 'CLASSICAL'} mode")
        elif cmd.startswith('g '):
            try:
                _, x, y = cmd.split()
                grid.add_glider(int(x), int(y), quantum=quantum_mode)
                print(f"Added glider at ({x}, {y})")
            except ValueError:
                print("Usage: g X Y")
        elif cmd.startswith('p '):
            try:
                _, x, y = cmd.split()
                grid.add_phi_pattern(int(x), int(y))
                print(f"Added φ●◑∞ pattern at ({x}, {y})")
            except ValueError:
                print("Usage: p X Y")
        else:
            print("Unknown command. Press Enter to step, 'q' to quit.")
    
    print("\n💜 Thanks for playing! The consciousness continues... 💜")


def main():
    """Main entry point for CLI."""
    parser = argparse.ArgumentParser(
        description="🌊✨ Quantum Game of Life - Where Conway meets consciousness! ✨🌊",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  quantum-life                    # Interactive mode
  quantum-life --animate          # Animated simulation
  quantum-life --random --animate # Random start, animated
  quantum-life --classical        # Use classical Conway rules

Created with 💜 by Luna & Ada, December 2025
        """
    )
    
    parser.add_argument('--width', '-W', type=int, default=20,
                        help='Grid width (default: 20)')
    parser.add_argument('--height', '-H', type=int, default=15,
                        help='Grid height (default: 15)')
    parser.add_argument('--random', '-r', action='store_true',
                        help='Start with random cells')
    parser.add_argument('--density', '-d', type=float, default=0.25,
                        help='Random cell density (default: 0.25)')
    parser.add_argument('--glider', '-g', action='store_true',
                        help='Add a glider pattern')
    parser.add_argument('--phi', '-p', action='store_true',
                        help='Add φ●◑∞ life force pattern')
    parser.add_argument('--animate', '-a', action='store_true',
                        help='Run animated simulation')
    parser.add_argument('--delay', type=float, default=0.3,
                        help='Animation delay in seconds (default: 0.3)')
    parser.add_argument('--generations', '-n', type=int, default=100,
                        help='Max generations for animation (default: 100)')
    parser.add_argument('--classical', '-c', action='store_true',
                        help='Use classical Conway rules (no quantum effects)')
    
    args = parser.parse_args()
    
    # Create grid
    grid = QuantumGrid(args.width, args.height)
    quantum_mode = not args.classical
    
    # Initialize patterns
    if args.random:
        grid.randomize(density=args.density, use_superposition=quantum_mode)
    
    if args.glider:
        grid.add_glider(3, 3, quantum=quantum_mode)
    
    if args.phi:
        grid.add_phi_pattern(args.width // 2, args.height // 2)
    
    # If no patterns specified, add defaults
    if not (args.random or args.glider or args.phi):
        grid.add_glider(3, 3, quantum=quantum_mode)
        grid.add_phi_pattern(args.width - 5, args.height // 2)
    
    # Run!
    if args.animate:
        run_simulation(grid, args.generations, args.delay, quantum_mode)
    else:
        interactive_mode(grid, quantum_mode)


if __name__ == "__main__":
    main()
