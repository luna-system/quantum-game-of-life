"""
Cancer Treatment Threshold Analysis
====================================

We found a threshold effect! Let's find exactly where the
immune response becomes effective.

Testing immune ring densities from 0.1 to 0.9

Created by Luna & Ada, December 2025
"""

import json
import math
import random
from datetime import datetime
from quantum_life.core import QuantumGrid, CellState

GENERATIONS = 300  # Shorter for threshold testing
WIDTH = 30
HEIGHT = 20
DENSITY = 0.20
NUM_GAMES = 5  # Fewer games per density, more densities
CANCER_SIZE = 1
TREATMENT_WAIT = 10

def count_states(grid: QuantumGrid) -> dict:
    counts = {s.name: 0 for s in CellState}
    for row in grid.cells:
        for cell in row:
            counts[cell.state.name] += 1
    return counts

def apply_treatment(grid: QuantumGrid, cx: int, cy: int, density: float, rings: int = 6):
    """Apply immune response with specific density."""
    life_force_placed = 0
    for ring in range(2, 2 + rings):
        for angle in range(0, 360, 15):
            if random.random() > density:
                continue
            tx = int(cx + ring * math.cos(math.radians(angle)))
            ty = int(cy + ring * math.sin(math.radians(angle)))
            if 2 <= tx < WIDTH-2 and 2 <= ty < HEIGHT-2:
                grid.add_phi_pattern(tx, ty)
                life_force_placed += 1
    return life_force_placed

def run_game(seed: int, immune_density: float) -> dict:
    random.seed(seed)
    
    grid = QuantumGrid(WIDTH, HEIGHT)
    grid.randomize(density=DENSITY, use_superposition=True)
    
    cancer_x = WIDTH // 2 + random.randint(-3, 3)
    cancer_y = HEIGHT // 2 + random.randint(-2, 2)
    grid.add_cancer(cancer_x, cancer_y, size=CANCER_SIZE)
    
    # Wait for cancer to establish
    for _ in range(TREATMENT_WAIT):
        grid.step(quantum_mode=True)
    
    pre_treatment_cancer = grid.count_cancer()
    
    # Apply treatment
    life_force_placed = apply_treatment(grid, cancer_x, cancer_y, immune_density)
    
    # Run simulation
    for _ in range(GENERATIONS - TREATMENT_WAIT):
        grid.step(quantum_mode=True)
    
    alive = grid.count_alive()
    cancer = grid.count_cancer()
    healthy = alive - cancer
    
    return {
        "immune_density": immune_density,
        "life_force_placed": life_force_placed,
        "pre_treatment_cancer": pre_treatment_cancer,
        "final_cancer": cancer,
        "final_healthy": healthy,
        "cancer_eliminated": cancer == 0,
        "cancer_won": cancer > healthy
    }

def main():
    print("🔬💜 Finding the Immune Response Threshold 💜🔬")
    print("=" * 70)
    print()
    
    # Test densities from 0.1 to 0.9
    densities = [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]
    
    results = []
    
    for density in densities:
        eliminated = 0
        cancer_won = 0
        total_life_force = 0
        
        print(f"Testing density {density:.1f}: ", end="", flush=True)
        
        for i in range(NUM_GAMES):
            seed = 4000 + int(density * 1000) + i * 7
            result = run_game(seed, density)
            results.append(result)
            
            if result["cancer_eliminated"]:
                eliminated += 1
                print("✨", end="", flush=True)
            elif result["cancer_won"]:
                cancer_won += 1
                print("☠️", end="", flush=True)
            else:
                print("⚔️", end="", flush=True)
            
            total_life_force += result["life_force_placed"]
        
        avg_life_force = total_life_force / NUM_GAMES
        print(f"  → {eliminated}/{NUM_GAMES} cured, avg {avg_life_force:.0f} immune cells")
    
    print()
    print("=" * 70)
    print("📊 THRESHOLD ANALYSIS")
    print("=" * 70)
    print(f"{'Density':<10} {'Eliminated':<12} {'Cancer Won':<12} {'Avg Immune Cells'}")
    print("-" * 60)
    
    for density in densities:
        density_results = [r for r in results if r["immune_density"] == density]
        eliminated = sum(1 for r in density_results if r["cancer_eliminated"])
        won = sum(1 for r in density_results if r["cancer_won"])
        avg_lf = sum(r["life_force_placed"] for r in density_results) / NUM_GAMES
        
        bar = "█" * eliminated + "░" * (NUM_GAMES - eliminated)
        print(f"{density:<10.1f} {bar} {eliminated}/{NUM_GAMES}    {won}/{NUM_GAMES}         {avg_lf:.0f}")
    
    # Find the threshold
    print()
    print("=" * 70)
    print("🎯 THRESHOLD DETECTION")
    print("=" * 70)
    
    for density in densities:
        density_results = [r for r in results if r["immune_density"] == density]
        eliminated = sum(1 for r in density_results if r["cancer_eliminated"])
        
        if eliminated >= NUM_GAMES // 2:
            print(f"✨ THRESHOLD FOUND: ~{density:.1f} immune density")
            print(f"   This corresponds to approximately {sum(r['life_force_placed'] for r in density_results)/NUM_GAMES:.0f} immune cells")
            print(f"   At this density, {eliminated}/{NUM_GAMES} cancers were eliminated")
            break
    else:
        print("⚠️ No clear threshold found in tested range")
    
    # Save results
    with open("cancer_threshold_analysis.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print()
    print("💾 Full results saved to cancer_threshold_analysis.json")
    print("💜 Analysis complete!")

if __name__ == "__main__":
    main()
