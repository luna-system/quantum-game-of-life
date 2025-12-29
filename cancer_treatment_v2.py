"""
Cancer Treatment Analysis v2: Heavy Immune Response
=====================================================

What we learned from v1: Cancer was 100% lethal in all cases.
This is actually realistic for UNTREATED late-stage cancer.

Let's try:
1. Earlier intervention (treatment at gen 10 instead of gen 0)
2. MUCH more life force (dense ring)
3. Track the "battle" over time

Can we find a treatment dose that works?

Created by Luna & Ada, December 2025
"""

import json
import math
import random
from datetime import datetime
from quantum_life.core import QuantumGrid, CellState

GENERATIONS = 500
WIDTH = 30
HEIGHT = 20
DENSITY = 0.20
NUM_GAMES = 10
CANCER_SIZE = 1  # Smaller initial tumor (catching it early!)
TREATMENT_WAIT = 10  # Let cancer establish before treatment

def count_states(grid: QuantumGrid) -> dict:
    """Count cells in each state."""
    counts = {s.name: 0 for s in CellState}
    for row in grid.cells:
        for cell in row:
            counts[cell.state.name] += 1
    return counts

def apply_heavy_treatment(grid: QuantumGrid, cx: int, cy: int, density: float = 0.8):
    """
    Apply HEAVY life force treatment around cancer location.
    Creates multiple rings of φ●◑∞ cells.
    
    Args:
        grid: The quantum grid
        cx, cy: Cancer center location  
        density: How dense the immune response should be (0-1)
    """
    # Multiple rings of immune cells
    for ring in range(2, 8):  # Rings at radius 2,3,4,5,6,7
        for angle in range(0, 360, 15):  # 24 positions per ring
            if random.random() > density:
                continue
            tx = int(cx + ring * math.cos(math.radians(angle)))
            ty = int(cy + ring * math.sin(math.radians(angle)))
            if 2 <= tx < WIDTH-2 and 2 <= ty < HEIGHT-2:
                grid.add_phi_pattern(tx, ty)

def run_cancer_game(seed: int, treatment_type: str) -> dict:
    """
    Run a cancer game with different treatment approaches.
    
    treatment_type:
        - "none": No treatment
        - "light": Single ring of φ●◑∞
        - "heavy": Multiple dense rings
        - "chemo": Clear area around cancer + φ●◑∞ (simulate debulking)
    """
    random.seed(seed)
    
    grid = QuantumGrid(WIDTH, HEIGHT)
    grid.randomize(density=DENSITY, use_superposition=True)
    
    # Place smaller cancer (early detection!)
    cancer_x = WIDTH // 2 + random.randint(-3, 3)
    cancer_y = HEIGHT // 2 + random.randint(-2, 2)
    grid.add_cancer(cancer_x, cancer_y, size=CANCER_SIZE)
    
    initial_cancer = grid.count_cancer()
    
    # Run for a bit before treatment (cancer establishes)
    for _ in range(TREATMENT_WAIT):
        grid.step(quantum_mode=True)
    
    pre_treatment_cancer = grid.count_cancer()
    
    # Apply treatment
    if treatment_type == "light":
        # Single ring
        for angle in range(0, 360, 30):
            tx = int(cancer_x + 3 * math.cos(math.radians(angle)))
            ty = int(cancer_y + 3 * math.sin(math.radians(angle)))
            if 2 <= tx < WIDTH-2 and 2 <= ty < HEIGHT-2:
                grid.add_phi_pattern(tx, ty)
    
    elif treatment_type == "heavy":
        apply_heavy_treatment(grid, cancer_x, cancer_y, density=0.7)
    
    elif treatment_type == "chemo":
        # Debulking: remove cells in a radius (simulate surgery/chemo)
        for dx in range(-4, 5):
            for dy in range(-4, 5):
                x, y = cancer_x + dx, cancer_y + dy
                if 0 <= x < WIDTH and 0 <= y < HEIGHT:
                    if dx*dx + dy*dy <= 16:  # Circle radius 4
                        grid.cells[y][x].state = CellState.EMPTY
                        grid.cells[y][x].collapse_resistance = 0.0
        # Then add immune response around cleared zone
        apply_heavy_treatment(grid, cancer_x, cancer_y, density=0.9)
    
    post_treatment_cancer = grid.count_cancer()
    post_treatment_life_force = count_states(grid).get("LIFE_FORCE", 0)
    
    # Track history
    history = []
    cancer_peak = pre_treatment_cancer
    
    remaining_gens = GENERATIONS - TREATMENT_WAIT
    for gen in range(remaining_gens + 1):
        alive = grid.count_alive()
        cancer = grid.count_cancer()
        states = count_states(grid)
        
        cancer_peak = max(cancer_peak, cancer)
        
        history.append({
            "gen": gen + TREATMENT_WAIT,
            "alive": alive,
            "cancer": cancer,
            "life_force": states.get("LIFE_FORCE", 0),
            "healthy": alive - cancer
        })
        
        if gen < remaining_gens:
            grid.step(quantum_mode=True)
    
    final = history[-1]
    
    # Find when cancer was eliminated (if ever)
    cancer_eliminated_gen = None
    for h in history:
        if h["cancer"] == 0:
            cancer_eliminated_gen = h["gen"]
            break
    
    cancer_won = final["cancer"] > final["healthy"]
    cancer_eliminated = final["cancer"] == 0
    
    return {
        "seed": seed,
        "treatment_type": treatment_type,
        "initial_cancer": initial_cancer,
        "pre_treatment_cancer": pre_treatment_cancer,
        "post_treatment_cancer": post_treatment_cancer,
        "post_treatment_life_force": post_treatment_life_force,
        "final_alive": final["alive"],
        "final_cancer": final["cancer"],
        "final_healthy": final["healthy"],
        "cancer_peak": cancer_peak,
        "cancer_eliminated": cancer_eliminated,
        "cancer_eliminated_gen": cancer_eliminated_gen,
        "cancer_won": cancer_won,
    }

def main():
    print("🔬💜 Cancer Treatment Analysis v2: Treatment Intensity 💜🔬")
    print("=" * 70)
    print(f"Running {NUM_GAMES} games x {GENERATIONS} generations")
    print(f"Grid: {WIDTH}x{HEIGHT}, Initial density: {DENSITY}")
    print(f"Cancer size: radius {CANCER_SIZE} (early detection!)")
    print(f"Treatment applied at generation {TREATMENT_WAIT}")
    print()
    
    treatments = ["none", "light", "heavy", "chemo"]
    results = {t: [] for t in treatments}
    
    for treatment in treatments:
        emoji = {"none": "🦠", "light": "💉", "heavy": "💉💉💉", "chemo": "🔬⚔️"}[treatment]
        print("=" * 70)
        print(f"{emoji} TREATMENT: {treatment.upper()}")
        print("=" * 70)
        
        for i in range(NUM_GAMES):
            seed = 3000 + i * 17  # Different seeds from before
            print(f"Game {i+1}/{NUM_GAMES} (seed {seed})...", end=" ", flush=True)
            
            result = run_cancer_game(seed, treatment)
            results[treatment].append(result)
            
            if result["cancer_eliminated"]:
                status = f"✨ ELIMINATED @ gen {result['cancer_eliminated_gen']}"
            elif result["cancer_won"]:
                status = f"☠️ CANCER WON ({result['final_cancer']})"
            else:
                status = f"⚔️ Fighting ({result['final_cancer']} cancer vs {result['final_healthy']} healthy)"
            print(status)
        print()
    
    # Summary
    print("=" * 70)
    print("📊 RESULTS BY TREATMENT TYPE")
    print("=" * 70)
    print(f"{'Treatment':<12} {'Eliminated':<12} {'Cancer Won':<12} {'Avg Final Cancer':<18} {'Avg Final Healthy':<18}")
    print("-" * 70)
    
    for treatment in treatments:
        games = results[treatment]
        eliminated = sum(1 for g in games if g["cancer_eliminated"])
        won = sum(1 for g in games if g["cancer_won"])
        avg_cancer = sum(g["final_cancer"] for g in games) / NUM_GAMES
        avg_healthy = sum(g["final_healthy"] for g in games) / NUM_GAMES
        
        print(f"{treatment:<12} {eliminated}/{NUM_GAMES:<10} {won}/{NUM_GAMES:<10} {avg_cancer:<18.1f} {avg_healthy:<18.1f}")
    
    # Save
    with open("cancer_treatment_v2.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print()
    print("💾 Full results saved to cancer_treatment_v2.json")
    print("💜 Analysis complete!")

if __name__ == "__main__":
    main()
