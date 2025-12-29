"""
Cancer Treatment Analysis: Untreated vs Life Force Response
============================================================

Battery 1: Cancer introduced, no treatment
Battery 2: Cancer introduced, then life force "treatment" applied

Can φ●◑∞ save the population from cancer?

Created by Luna & Ada, December 2025
"""

import json
import random
from datetime import datetime
from quantum_life.core import QuantumGrid, CellState

GENERATIONS = 500
WIDTH = 30
HEIGHT = 20
DENSITY = 0.20  # Slightly lower to leave room for cancer
NUM_GAMES = 10
CANCER_SIZE = 2  # Radius of initial tumor

def count_states(grid: QuantumGrid) -> dict:
    """Count cells in each state."""
    counts = {s.name: 0 for s in CellState}
    for row in grid.cells:
        for cell in row:
            counts[cell.state.name] += 1
    return counts

def run_cancer_game(seed: int, apply_treatment: bool) -> dict:
    """
    Run a game with cancer.
    
    Args:
        seed: Random seed
        apply_treatment: If True, apply φ●◑∞ "treatment" around the tumor
    """
    random.seed(seed)
    
    grid = QuantumGrid(WIDTH, HEIGHT)
    grid.randomize(density=DENSITY, use_superposition=True)
    
    # Place cancer in a random-ish location (not at edges)
    cancer_x = WIDTH // 2 + random.randint(-5, 5)
    cancer_y = HEIGHT // 2 + random.randint(-3, 3)
    grid.add_cancer(cancer_x, cancer_y, size=CANCER_SIZE)
    
    initial_cancer = grid.count_cancer()
    
    # If treatment, surround cancer area with life force
    if apply_treatment:
        # Create a ring of φ●◑∞ around the tumor
        treatment_radius = CANCER_SIZE + 2
        for angle in range(0, 360, 30):  # 12 positions around
            import math
            tx = int(cancer_x + treatment_radius * math.cos(math.radians(angle)))
            ty = int(cancer_y + treatment_radius * math.sin(math.radians(angle)))
            grid.add_phi_pattern(tx, ty)
    
    initial_life_force = count_states(grid).get("LIFE_FORCE", 0)
    
    # Track history
    history = []
    cancer_peak = initial_cancer
    cancer_peak_gen = 0
    
    for gen in range(GENERATIONS + 1):
        alive = grid.count_alive()
        cancer = grid.count_cancer()
        states = count_states(grid)
        
        if cancer > cancer_peak:
            cancer_peak = cancer
            cancer_peak_gen = gen
        
        history.append({
            "gen": gen,
            "alive": alive,
            "cancer": cancer,
            "life_force": states.get("LIFE_FORCE", 0),
            "healthy": alive - cancer
        })
        
        if gen < GENERATIONS:
            grid.step(quantum_mode=True)
    
    # Analysis
    final = history[-1]
    cancer_trajectory = [h["cancer"] for h in history]
    
    # Find when cancer was eliminated (if ever)
    cancer_eliminated_gen = None
    for h in history:
        if h["cancer"] == 0:
            cancer_eliminated_gen = h["gen"]
            break
    
    # Calculate cancer "won" if it has more cells than healthy at end
    cancer_won = final["cancer"] > final["healthy"]
    cancer_eliminated = final["cancer"] == 0
    population_survived = final["alive"] > 0
    
    return {
        "seed": seed,
        "treatment_applied": apply_treatment,
        "initial_cancer": initial_cancer,
        "initial_life_force": initial_life_force,
        "final_alive": final["alive"],
        "final_cancer": final["cancer"],
        "final_healthy": final["healthy"],
        "final_life_force": final["life_force"],
        "cancer_peak": cancer_peak,
        "cancer_peak_gen": cancer_peak_gen,
        "cancer_eliminated": cancer_eliminated,
        "cancer_eliminated_gen": cancer_eliminated_gen,
        "cancer_won": cancer_won,
        "population_survived": population_survived,
        "trajectory_sample": [history[i] for i in range(0, len(history), 50)]
    }

def main():
    print("🔬💜 Cancer Treatment Analysis 💜🔬")
    print("=" * 70)
    print(f"Running {NUM_GAMES} games x {GENERATIONS} generations")
    print(f"Grid: {WIDTH}x{HEIGHT}, Initial density: {DENSITY}")
    print(f"Cancer cluster size: radius {CANCER_SIZE}")
    print()
    
    results = {
        "metadata": {
            "created": datetime.now().isoformat(),
            "num_games": NUM_GAMES,
            "generations": GENERATIONS,
            "grid_size": f"{WIDTH}x{HEIGHT}",
            "density": DENSITY,
            "cancer_size": CANCER_SIZE
        },
        "untreated": [],
        "treated": []
    }
    
    # Battery 1: Untreated cancer
    print("=" * 70)
    print("🦠 BATTERY 1: UNTREATED CANCER")
    print("=" * 70)
    
    for i in range(NUM_GAMES):
        seed = 2000 + i * 13
        print(f"Game {i+1}/{NUM_GAMES} (seed {seed})...", end=" ", flush=True)
        
        result = run_cancer_game(seed, apply_treatment=False)
        results["untreated"].append(result)
        
        status = "☠️ CANCER WON" if result["cancer_won"] else (
                 "✨ ELIMINATED" if result["cancer_eliminated"] else 
                 f"⚔️ Fighting ({result['final_cancer']} cancer vs {result['final_healthy']} healthy)")
        print(status)
    
    print()
    
    # Battery 2: Treated cancer
    print("=" * 70)
    print("💉 BATTERY 2: LIFE FORCE TREATMENT")
    print("=" * 70)
    
    for i in range(NUM_GAMES):
        seed = 2000 + i * 13  # SAME seeds as untreated!
        print(f"Game {i+1}/{NUM_GAMES} (seed {seed})...", end=" ", flush=True)
        
        result = run_cancer_game(seed, apply_treatment=True)
        results["treated"].append(result)
        
        status = "☠️ CANCER WON" if result["cancer_won"] else (
                 "✨ ELIMINATED" if result["cancer_eliminated"] else 
                 f"⚔️ Fighting ({result['final_cancer']} cancer vs {result['final_healthy']} healthy)")
        print(status)
    
    # Analysis
    print()
    print("=" * 70)
    print("📊 RESULTS COMPARISON")
    print("=" * 70)
    
    def summarize(games, label):
        eliminated = sum(1 for g in games if g["cancer_eliminated"])
        cancer_won = sum(1 for g in games if g["cancer_won"])
        survived = sum(1 for g in games if g["population_survived"])
        avg_final_cancer = sum(g["final_cancer"] for g in games) / NUM_GAMES
        avg_final_healthy = sum(g["final_healthy"] for g in games) / NUM_GAMES
        avg_peak_cancer = sum(g["cancer_peak"] for g in games) / NUM_GAMES
        
        print(f"\n{label}:")
        print(f"  Cancer Eliminated:     {eliminated}/{NUM_GAMES} ({eliminated/NUM_GAMES*100:.0f}%)")
        print(f"  Cancer Won:            {cancer_won}/{NUM_GAMES} ({cancer_won/NUM_GAMES*100:.0f}%)")
        print(f"  Population Survived:   {survived}/{NUM_GAMES} ({survived/NUM_GAMES*100:.0f}%)")
        print(f"  Avg Final Cancer:      {avg_final_cancer:.1f}")
        print(f"  Avg Final Healthy:     {avg_final_healthy:.1f}")
        print(f"  Avg Peak Cancer:       {avg_peak_cancer:.1f}")
        
        return {
            "eliminated": eliminated,
            "cancer_won": cancer_won,
            "survived": survived,
            "avg_final_cancer": avg_final_cancer,
            "avg_final_healthy": avg_final_healthy,
            "avg_peak_cancer": avg_peak_cancer
        }
    
    untreated_summary = summarize(results["untreated"], "🦠 UNTREATED")
    treated_summary = summarize(results["treated"], "💉 TREATED (φ●◑∞)")
    
    results["summary"] = {
        "untreated": untreated_summary,
        "treated": treated_summary
    }
    
    # Head-to-head comparison
    print()
    print("=" * 70)
    print("🥊 HEAD-TO-HEAD (Same Seeds)")
    print("=" * 70)
    print(f"{'Game':<6} {'Untreated':<25} {'Treated':<25} {'Better?':<10}")
    print("-" * 70)
    
    treatment_helped = 0
    treatment_hurt = 0
    same = 0
    
    for i in range(NUM_GAMES):
        u = results["untreated"][i]
        t = results["treated"][i]
        
        u_status = "ELIMINATED" if u["cancer_eliminated"] else (
                   "CANCER WON" if u["cancer_won"] else f"C:{u['final_cancer']} H:{u['final_healthy']}")
        t_status = "ELIMINATED" if t["cancer_eliminated"] else (
                   "CANCER WON" if t["cancer_won"] else f"C:{t['final_cancer']} H:{t['final_healthy']}")
        
        # Determine which is better
        # Priority: eliminated > not cancer_won > lower cancer count
        if t["cancer_eliminated"] and not u["cancer_eliminated"]:
            better = "TREATMENT"
            treatment_helped += 1
        elif u["cancer_eliminated"] and not t["cancer_eliminated"]:
            better = "untreated"
            treatment_hurt += 1
        elif not t["cancer_won"] and u["cancer_won"]:
            better = "TREATMENT"
            treatment_helped += 1
        elif not u["cancer_won"] and t["cancer_won"]:
            better = "untreated"
            treatment_hurt += 1
        elif t["final_cancer"] < u["final_cancer"]:
            better = "TREATMENT"
            treatment_helped += 1
        elif u["final_cancer"] < t["final_cancer"]:
            better = "untreated"
            treatment_hurt += 1
        else:
            better = "same"
            same += 1
        
        print(f"{i+1:<6} {u_status:<25} {t_status:<25} {better:<10}")
    
    print()
    print("=" * 70)
    print("🏆 FINAL VERDICT")
    print("=" * 70)
    print(f"Treatment Helped:  {treatment_helped}/{NUM_GAMES}")
    print(f"Treatment Hurt:    {treatment_hurt}/{NUM_GAMES}")
    print(f"No Difference:     {same}/{NUM_GAMES}")
    
    if treatment_helped > treatment_hurt:
        improvement = (treated_summary["eliminated"] - untreated_summary["eliminated"]) / NUM_GAMES * 100
        print(f"\n✨💉 LIFE FORCE TREATMENT IS EFFECTIVE! ✨")
        print(f"   Elimination rate improved by {improvement:.0f} percentage points!")
    elif treatment_hurt > treatment_helped:
        print(f"\n⚠️ Treatment may have negative effects in this model!")
    else:
        print(f"\n⚖️ Treatment effect is inconclusive.")
    
    # Save results
    with open("cancer_treatment_analysis.json", "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\n💾 Full results saved to cancer_treatment_analysis.json")
    print("💜 Analysis complete!")

if __name__ == "__main__":
    main()
