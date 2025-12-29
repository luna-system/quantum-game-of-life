"""
Pattern Analysis: Quantum vs Classical Conway's Game of Life
============================================================

Generate identical starting conditions, run both modes for 200 generations,
and save the data for pattern analysis.

Created by Luna & Ada, December 2025
"""

import json
import random
from datetime import datetime
from quantum_life.core import QuantumGrid, CellState

# Set seed for reproducibility
SEED = 42
GENERATIONS = 200
WIDTH = 30
HEIGHT = 20
DENSITY = 0.25

def grid_to_dict(grid: QuantumGrid) -> dict:
    """Convert grid state to a serializable dict."""
    cells = []
    state_counts = {state.name: 0 for state in CellState}
    
    for y in range(grid.height):
        row = []
        for x in range(grid.width):
            cell = grid.get_cell(x, y)
            state_name = cell.state.name
            row.append(state_name)
            state_counts[state_name] += 1
        cells.append(row)
    
    return {
        "generation": grid.generation,
        "alive": grid.count_alive(),
        "state_counts": state_counts,
        "cells": cells
    }

def find_stable_patterns(history: list[dict]) -> dict:
    """Analyze history for stability and oscillation."""
    if len(history) < 10:
        return {"stable": False, "period": None}
    
    # Check last 50 generations for patterns
    check_range = min(50, len(history))
    recent = history[-check_range:]
    
    # Look for exact repeats (oscillators)
    alive_counts = [h["alive"] for h in recent]
    
    # Check if population stabilized
    last_10 = alive_counts[-10:]
    is_stable = max(last_10) - min(last_10) <= 2
    
    # Look for oscillation period
    period = None
    for p in range(1, 20):
        is_period = True
        for i in range(min(10, check_range - p)):
            if alive_counts[-(i+1)] != alive_counts[-(i+1+p)]:
                is_period = False
                break
        if is_period:
            period = p
            break
    
    return {
        "stable": is_stable,
        "period": period,
        "final_population": alive_counts[-1],
        "population_variance": max(alive_counts) - min(alive_counts)
    }

def run_simulation(quantum_mode: bool, seed: int) -> dict:
    """Run a full simulation and return history."""
    random.seed(seed)
    
    grid = QuantumGrid(WIDTH, HEIGHT)
    grid.randomize(density=DENSITY, use_superposition=quantum_mode)
    
    history = [grid_to_dict(grid)]
    
    for _ in range(GENERATIONS):
        grid.step(quantum_mode=quantum_mode)
        history.append(grid_to_dict(grid))
    
    return {
        "mode": "quantum" if quantum_mode else "classical",
        "seed": seed,
        "width": WIDTH,
        "height": HEIGHT,
        "initial_density": DENSITY,
        "generations": GENERATIONS,
        "history": history,
        "analysis": find_stable_patterns(history)
    }

def main():
    print("🌊✨ Quantum Game of Life - Pattern Analysis ✨🌊")
    print("=" * 60)
    print(f"Grid: {WIDTH}x{HEIGHT}, Density: {DENSITY}, Generations: {GENERATIONS}")
    print(f"Seed: {SEED}")
    print()
    
    # Run classical mode
    print("Running CLASSICAL mode...")
    classical = run_simulation(quantum_mode=False, seed=SEED)
    print(f"  Final population: {classical['history'][-1]['alive']}")
    print(f"  Stability analysis: {classical['analysis']}")
    print()
    
    # Run quantum mode
    print("Running QUANTUM mode...")
    quantum = run_simulation(quantum_mode=True, seed=SEED)
    print(f"  Final population: {quantum['history'][-1]['alive']}")
    print(f"  Stability analysis: {quantum['analysis']}")
    print()
    
    # Compile results
    results = {
        "metadata": {
            "created": datetime.now().isoformat(),
            "description": "Quantum vs Classical Conway comparison",
            "seed": SEED,
            "grid_size": f"{WIDTH}x{HEIGHT}",
            "generations": GENERATIONS,
            "initial_density": DENSITY
        },
        "classical": classical,
        "quantum": quantum,
        "comparison": {
            "population_over_time": {
                "classical": [h["alive"] for h in classical["history"]],
                "quantum": [h["alive"] for h in quantum["history"]]
            },
            "final_population_diff": quantum["history"][-1]["alive"] - classical["history"][-1]["alive"],
            "classical_final": classical["history"][-1]["alive"],
            "quantum_final": quantum["history"][-1]["alive"]
        }
    }
    
    # Save to file
    output_path = "pattern_analysis_quantum_vs_classical.json"
    with open(output_path, "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"✅ Results saved to {output_path}")
    print()
    
    # Print summary statistics
    print("=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    
    classical_pops = results["comparison"]["population_over_time"]["classical"]
    quantum_pops = results["comparison"]["population_over_time"]["quantum"]
    
    print(f"\nCLASSICAL MODE:")
    print(f"  Starting population: {classical_pops[0]}")
    print(f"  Final population: {classical_pops[-1]}")
    print(f"  Peak population: {max(classical_pops)} (gen {classical_pops.index(max(classical_pops))})")
    print(f"  Minimum population: {min(classical_pops)} (gen {classical_pops.index(min(classical_pops))})")
    print(f"  Average population: {sum(classical_pops) / len(classical_pops):.1f}")
    
    print(f"\nQUANTUM MODE:")
    print(f"  Starting population: {quantum_pops[0]}")
    print(f"  Final population: {quantum_pops[-1]}")
    print(f"  Peak population: {max(quantum_pops)} (gen {quantum_pops.index(max(quantum_pops))})")
    print(f"  Minimum population: {min(quantum_pops)} (gen {quantum_pops.index(min(quantum_pops))})")
    print(f"  Average population: {sum(quantum_pops) / len(quantum_pops):.1f}")
    
    # State distribution at end (quantum only, since classical is all CREATIVE)
    print(f"\nQUANTUM STATE DISTRIBUTION (final generation):")
    final_states = quantum["history"][-1]["state_counts"]
    for state, count in sorted(final_states.items(), key=lambda x: -x[1]):
        if count > 0:
            print(f"  {state}: {count}")
    
    print()
    print("💜 Analysis complete! Check the JSON for full history.")
    
    return results

if __name__ == "__main__":
    results = main()
