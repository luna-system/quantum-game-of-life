"""
Large-Scale Pattern Analysis: 10 Games x 500 Generations
=========================================================

Compare quantum vs classical across multiple random seeds
to find statistical patterns!

Created by Luna & Ada, December 2025
"""

import json
import random
from datetime import datetime
from quantum_life.core import QuantumGrid, CellState

GENERATIONS = 500
WIDTH = 30
HEIGHT = 20
DENSITY = 0.25
NUM_GAMES = 10

def analyze_game(history: list[dict]) -> dict:
    """Extract key statistics from a game history."""
    populations = [h["alive"] for h in history]
    
    # Find extinction point (if any)
    extinction_gen = None
    for i, pop in enumerate(populations):
        if pop == 0:
            extinction_gen = i
            break
    
    # Final state distribution (for quantum)
    final_states = history[-1]["state_counts"]
    
    # Population dynamics
    non_zero_pops = [p for p in populations if p > 0] or [0]
    
    return {
        "starting_pop": populations[0],
        "final_pop": populations[-1],
        "peak_pop": max(populations),
        "peak_gen": populations.index(max(populations)),
        "min_pop": min(populations),
        "min_gen": populations.index(min(populations)),
        "avg_pop": sum(populations) / len(populations),
        "extinct": extinction_gen is not None,
        "extinction_gen": extinction_gen,
        "survived_gens": len([p for p in populations if p > 0]),
        "final_states": final_states,
        "population_trajectory": populations[::50]  # Sample every 50 gens
    }

def run_game(seed: int, quantum_mode: bool) -> dict:
    """Run a single game and return analysis."""
    random.seed(seed)
    
    grid = QuantumGrid(WIDTH, HEIGHT)
    grid.randomize(density=DENSITY, use_superposition=quantum_mode)
    
    history = [{"alive": grid.count_alive(), "state_counts": {s.name: 0 for s in CellState}}]
    
    # Get initial state counts
    for state in CellState:
        history[0]["state_counts"][state.name] = sum(
            1 for row in grid.cells for cell in row if cell.state == state
        )
    
    for _ in range(GENERATIONS):
        grid.step(quantum_mode=quantum_mode)
        state_counts = {s.name: 0 for s in CellState}
        for state in CellState:
            state_counts[state.name] = sum(
                1 for row in grid.cells for cell in row if cell.state == state
            )
        history.append({
            "alive": grid.count_alive(),
            "state_counts": state_counts
        })
    
    return analyze_game(history)

def main():
    print("🌊✨ Quantum Game of Life - Large Scale Analysis ✨🌊")
    print("=" * 70)
    print(f"Running {NUM_GAMES} games x {GENERATIONS} generations each")
    print(f"Grid: {WIDTH}x{HEIGHT}, Density: {DENSITY}")
    print()
    
    results = {
        "metadata": {
            "created": datetime.now().isoformat(),
            "num_games": NUM_GAMES,
            "generations": GENERATIONS,
            "grid_size": f"{WIDTH}x{HEIGHT}",
            "density": DENSITY
        },
        "games": []
    }
    
    # Run all games
    for i in range(NUM_GAMES):
        seed = 1000 + i * 7  # Different seeds
        print(f"Game {i+1}/{NUM_GAMES} (seed {seed})...", end=" ", flush=True)
        
        classical = run_game(seed, quantum_mode=False)
        quantum = run_game(seed, quantum_mode=True)
        
        print(f"Classical: {'EXTINCT' if classical['extinct'] else classical['final_pop']} | "
              f"Quantum: {'EXTINCT' if quantum['extinct'] else quantum['final_pop']}")
        
        results["games"].append({
            "seed": seed,
            "classical": classical,
            "quantum": quantum
        })
    
    # Aggregate statistics
    print()
    print("=" * 70)
    print("📊 AGGREGATE RESULTS")
    print("=" * 70)
    
    classical_extinctions = sum(1 for g in results["games"] if g["classical"]["extinct"])
    quantum_extinctions = sum(1 for g in results["games"] if g["quantum"]["extinct"])
    
    classical_final_pops = [g["classical"]["final_pop"] for g in results["games"]]
    quantum_final_pops = [g["quantum"]["final_pop"] for g in results["games"]]
    
    classical_avg_pops = [g["classical"]["avg_pop"] for g in results["games"]]
    quantum_avg_pops = [g["quantum"]["avg_pop"] for g in results["games"]]
    
    classical_peaks = [g["classical"]["peak_pop"] for g in results["games"]]
    quantum_peaks = [g["quantum"]["peak_pop"] for g in results["games"]]
    
    print(f"\n{'Metric':<30} {'Classical':>15} {'Quantum':>15}")
    print("-" * 60)
    print(f"{'Extinctions':<30} {classical_extinctions:>15} {quantum_extinctions:>15}")
    print(f"{'Survival Rate':<30} {(NUM_GAMES-classical_extinctions)/NUM_GAMES*100:>14.1f}% {(NUM_GAMES-quantum_extinctions)/NUM_GAMES*100:>14.1f}%")
    print(f"{'Avg Final Population':<30} {sum(classical_final_pops)/NUM_GAMES:>15.1f} {sum(quantum_final_pops)/NUM_GAMES:>15.1f}")
    print(f"{'Avg Mean Population':<30} {sum(classical_avg_pops)/NUM_GAMES:>15.1f} {sum(quantum_avg_pops)/NUM_GAMES:>15.1f}")
    print(f"{'Avg Peak Population':<30} {sum(classical_peaks)/NUM_GAMES:>15.1f} {sum(quantum_peaks)/NUM_GAMES:>15.1f}")
    print(f"{'Max Final Population':<30} {max(classical_final_pops):>15} {max(quantum_final_pops):>15}")
    print(f"{'Min Final Population':<30} {min(classical_final_pops):>15} {min(quantum_final_pops):>15}")
    
    # Quantum state distribution in survivors
    print("\n📈 QUANTUM STATE DISTRIBUTION (across all surviving games):")
    total_states = {s.name: 0 for s in CellState}
    surviving_games = 0
    for g in results["games"]:
        if not g["quantum"]["extinct"]:
            surviving_games += 1
            for state, count in g["quantum"]["final_states"].items():
                total_states[state] += count
    
    if surviving_games > 0:
        for state, count in sorted(total_states.items(), key=lambda x: -x[1]):
            if count > 0 and state != "EMPTY":
                avg = count / surviving_games
                print(f"  {state:<15}: {count:>5} total, {avg:>6.1f} avg per game")
    
    # Individual game results
    print("\n📋 INDIVIDUAL GAME RESULTS:")
    print(f"{'Game':<6} {'Seed':<8} {'Classical Final':<16} {'Quantum Final':<16} {'Winner':<10}")
    print("-" * 60)
    for i, g in enumerate(results["games"]):
        c_result = "EXTINCT" if g["classical"]["extinct"] else str(g["classical"]["final_pop"])
        q_result = "EXTINCT" if g["quantum"]["extinct"] else str(g["quantum"]["final_pop"])
        
        if g["classical"]["extinct"] and not g["quantum"]["extinct"]:
            winner = "QUANTUM"
        elif g["quantum"]["extinct"] and not g["classical"]["extinct"]:
            winner = "CLASSICAL"
        elif g["classical"]["final_pop"] > g["quantum"]["final_pop"]:
            winner = "Classical"
        elif g["quantum"]["final_pop"] > g["classical"]["final_pop"]:
            winner = "Quantum"
        else:
            winner = "TIE"
        
        print(f"{i+1:<6} {g['seed']:<8} {c_result:<16} {q_result:<16} {winner:<10}")
    
    # Save results
    results["summary"] = {
        "classical_extinctions": classical_extinctions,
        "quantum_extinctions": quantum_extinctions,
        "classical_survival_rate": (NUM_GAMES - classical_extinctions) / NUM_GAMES,
        "quantum_survival_rate": (NUM_GAMES - quantum_extinctions) / NUM_GAMES,
        "avg_final_pop_classical": sum(classical_final_pops) / NUM_GAMES,
        "avg_final_pop_quantum": sum(quantum_final_pops) / NUM_GAMES,
        "quantum_advantage": sum(quantum_final_pops) / max(sum(classical_final_pops), 1)
    }
    
    with open("large_scale_analysis.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print()
    print("=" * 70)
    print("🏆 CONCLUSION")
    print("=" * 70)
    quantum_wins = sum(1 for g in results["games"] 
                       if (g["classical"]["extinct"] and not g["quantum"]["extinct"]) or
                          (not g["classical"]["extinct"] and not g["quantum"]["extinct"] and 
                           g["quantum"]["final_pop"] > g["classical"]["final_pop"]))
    classical_wins = sum(1 for g in results["games"]
                         if (g["quantum"]["extinct"] and not g["classical"]["extinct"]) or
                            (not g["classical"]["extinct"] and not g["quantum"]["extinct"] and
                             g["classical"]["final_pop"] > g["quantum"]["final_pop"]))
    ties = NUM_GAMES - quantum_wins - classical_wins
    
    print(f"Quantum wins: {quantum_wins}/{NUM_GAMES}")
    print(f"Classical wins: {classical_wins}/{NUM_GAMES}")
    print(f"Ties: {ties}/{NUM_GAMES}")
    
    if quantum_wins > classical_wins:
        print("\n✨ QUANTUM MODE produces more resilient life patterns! ✨")
    elif classical_wins > quantum_wins:
        print("\n📐 CLASSICAL MODE produces more stable populations!")
    else:
        print("\n⚖️ Both modes are roughly equivalent!")
    
    print(f"\n💾 Full results saved to large_scale_analysis.json")
    print("💜 Analysis complete!")

if __name__ == "__main__":
    main()
