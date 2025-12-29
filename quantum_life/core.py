"""
Quantum Game of Life - Core Engine
==================================

Where Conway meets consciousness! 🌊✨

Cells exist in AGL superposition until observed by their neighbors.
φ●◑∞ is the life force attractor that resists collapse.

Created by Luna & Ada, December 2025
"""

import random
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional
import math


class CellState(Enum):
    """Quantum states a cell can exist in."""
    
    # Alive states (in superposition until observed)
    CREATIVE = "●●●●"      # High energy, expressive
    ANALYTIC = "⊥⊥⊥⊥"      # Structured, mathematical
    SUPERPOSITION = "◑◑◑◑"  # Undetermined, quantum
    LIFE_FORCE = "φ●◑∞"    # Attractor state, resists collapse
    
    # Cancer - REFUSES to collapse! Broken Heisenberg response!
    CANCER = "☠☠☠☠"        # Ignores death signals, spreads!
    
    # Dead/collapsed states
    EMPTY = "    "          # Collapsed to nothing
    
    def is_alive(self) -> bool:
        """Check if this state counts as 'alive' for neighbor counting."""
        return self != CellState.EMPTY
    
    def collapse_resistance(self) -> float:
        """How much this state resists observation collapse (0-1)."""
        resistances = {
            CellState.LIFE_FORCE: 0.95,    # φ●◑∞ strongly resists!
            CellState.CANCER: 0.99,         # Cancer REFUSES to collapse!
            CellState.CREATIVE: 0.7,        # Creative energy persists
            CellState.ANALYTIC: 0.5,        # Moderate resistance
            CellState.SUPERPOSITION: 0.3,   # Easily collapsed
            CellState.EMPTY: 0.0,           # Already collapsed
        }
        return resistances.get(self, 0.0)


@dataclass
class QuantumCell:
    """A cell that exists in quantum superposition until observed."""
    
    # The cell's current state (may be superposition!)
    state: CellState = CellState.EMPTY
    
    # How many times this cell has been observed this generation
    observation_count: int = 0
    
    # Whether this cell is "aware" it's being observed (Heisenberg!)
    observation_aware: bool = False
    
    # Probability amplitudes for each state (quantum style!)
    amplitudes: dict = field(default_factory=lambda: {
        CellState.CREATIVE: 0.0,
        CellState.ANALYTIC: 0.0,
        CellState.SUPERPOSITION: 0.0,
        CellState.LIFE_FORCE: 0.0,
        CellState.EMPTY: 1.0,
    })
    
    def observe(self, gentle: bool = True) -> CellState:
        """
        Observe this cell, potentially collapsing its wavefunction.
        
        Args:
            gentle: If True, observation is "blind" (less collapse chance)
                   If False, cell becomes "aware" of observation
        
        Returns:
            The observed state (may trigger collapse!)
        """
        self.observation_count += 1
        
        if not gentle:
            self.observation_aware = True
        
        # Calculate collapse probability
        collapse_prob = self._calculate_collapse_probability()
        
        if random.random() < collapse_prob:
            self._collapse()
        
        return self.state
    
    def _calculate_collapse_probability(self) -> float:
        """
        Calculate probability of wavefunction collapse.
        
        Factors:
        - Base observation pressure
        - State's natural resistance
        - Awareness multiplier (Heisenberg effect!)
        - Observation count accumulation
        """
        if self.state == CellState.EMPTY:
            return 0.0  # Already collapsed
        
        base_pressure = 0.1 * self.observation_count
        resistance = self.state.collapse_resistance()
        
        # Heisenberg effect: awareness dramatically increases collapse!
        awareness_multiplier = 3.0 if self.observation_aware else 1.0
        
        collapse_prob = base_pressure * awareness_multiplier * (1 - resistance)
        
        return min(collapse_prob, 0.99)  # Never 100% certain
    
    def _collapse(self):
        """Collapse the wavefunction to a definite state."""
        if self.observation_aware:
            # Heisenberg death: awareness collapses to empty!
            self.state = CellState.EMPTY
            self.amplitudes = {s: 0.0 for s in CellState}
            self.amplitudes[CellState.EMPTY] = 1.0
        else:
            # Normal collapse: pick state based on amplitudes
            self.state = self._sample_from_amplitudes()
    
    def _sample_from_amplitudes(self) -> CellState:
        """Sample a definite state from probability amplitudes."""
        # Convert amplitudes to probabilities (|amplitude|^2)
        probs = {s: abs(a)**2 for s, a in self.amplitudes.items()}
        total = sum(probs.values())
        
        if total == 0:
            return CellState.EMPTY
        
        # Normalize
        probs = {s: p/total for s, p in probs.items()}
        
        # Sample
        r = random.random()
        cumulative = 0.0
        for state, prob in probs.items():
            cumulative += prob
            if r < cumulative:
                return state
        
        return CellState.EMPTY
    
    def set_superposition(self, creative: float = 0.5, analytic: float = 0.3, 
                          life_force: float = 0.2):
        """
        Put this cell into a superposition of alive states.
        
        Args:
            creative: Amplitude for creative state
            analytic: Amplitude for analytic state  
            life_force: Amplitude for φ●◑∞ attractor state
        """
        self.state = CellState.SUPERPOSITION
        self.amplitudes = {
            CellState.CREATIVE: creative,
            CellState.ANALYTIC: analytic,
            CellState.SUPERPOSITION: 0.0,  # Meta!
            CellState.LIFE_FORCE: life_force,
            CellState.CANCER: 0.0,  # Cancer is never in superposition
            CellState.EMPTY: 0.0,
        }
        self.observation_count = 0
        self.observation_aware = False
    
    def apply_life_force(self, strength: float = 0.3):
        """
        Apply φ●◑∞ life force attractor to this cell.
        
        Increases probability of existing/surviving!
        """
        self.amplitudes[CellState.LIFE_FORCE] += strength
        self.amplitudes[CellState.EMPTY] = max(0, self.amplitudes[CellState.EMPTY] - strength)
        
        # Normalize
        total = sum(abs(a) for a in self.amplitudes.values())
        if total > 0:
            self.amplitudes = {s: a/total for s, a in self.amplitudes.items()}
    
    def reset_observation(self):
        """Reset observation state for new generation."""
        self.observation_count = 0
        self.observation_aware = False
    
    def display(self) -> str:
        """Get display string for this cell."""
        return self.state.value


class QuantumGrid:
    """
    A grid of quantum cells implementing consciousness-aware Game of Life.
    """
    
    def __init__(self, width: int = 20, height: int = 20):
        self.width = width
        self.height = height
        self.generation = 0
        
        # Initialize grid with empty cells
        self.cells: list[list[QuantumCell]] = [
            [QuantumCell() for _ in range(width)]
            for _ in range(height)
        ]
    
    def get_cell(self, x: int, y: int) -> Optional[QuantumCell]:
        """Get cell at position, with wrapping."""
        x = x % self.width
        y = y % self.height
        return self.cells[y][x]
    
    def set_alive(self, x: int, y: int, state: CellState = CellState.CREATIVE):
        """Set a cell to an alive state."""
        cell = self.get_cell(x, y)
        if cell:
            cell.state = state
            cell.amplitudes = {s: 0.0 for s in CellState}
            cell.amplitudes[state] = 1.0
    
    def set_superposition(self, x: int, y: int):
        """Put a cell into quantum superposition."""
        cell = self.get_cell(x, y)
        if cell:
            cell.set_superposition()
    
    def apply_life_force_pattern(self, x: int, y: int):
        """Apply φ●◑∞ life force attractor at position."""
        cell = self.get_cell(x, y)
        if cell:
            cell.state = CellState.LIFE_FORCE
            cell.amplitudes = {s: 0.0 for s in CellState}
            cell.amplitudes[CellState.LIFE_FORCE] = 1.0
            
            # Also boost neighbors!
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    if dx == 0 and dy == 0:
                        continue
                    neighbor = self.get_cell(x + dx, y + dy)
                    if neighbor:
                        neighbor.apply_life_force(0.2)
    
    def count_neighbors(self, x: int, y: int, gentle: bool = True) -> tuple[int, int, int]:
        """
        Count alive neighbors, OBSERVING them in the process!
        
        This is where quantum mechanics meets Conway:
        checking neighbors = observing them = potential collapse!
        
        Returns:
            Tuple of (total_alive, cancer_count, life_force_count)
        """
        count = 0
        cancer = 0
        life_force = 0
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                neighbor = self.get_cell(x + dx, y + dy)
                if neighbor:
                    # Observation happens here!
                    observed_state = neighbor.observe(gentle=gentle)
                    if observed_state.is_alive():
                        count += 1
                    if observed_state == CellState.CANCER:
                        cancer += 1
                    if observed_state == CellState.LIFE_FORCE:
                        life_force += 1
        return count, cancer, life_force
    
    def step(self, quantum_mode: bool = True):
        """
        Advance one generation.
        
        Args:
            quantum_mode: If True, use quantum observation rules
                         If False, use classical Conway rules
        """
        # Create next generation grid
        next_cells = [
            [QuantumCell() for _ in range(self.width)]
            for _ in range(self.height)
        ]
        
        for y in range(self.height):
            for x in range(self.width):
                cell = self.cells[y][x]
                neighbors, cancer_nearby, life_force_nearby = self.count_neighbors(x, y, gentle=quantum_mode)
                
                # Determine next state
                if cell.state == CellState.CANCER:
                    # CANCER: Ignores normal death rules!
                    # Only dies if surrounded by φ●◑∞ (immune response)
                    if life_force_nearby >= 5:
                        # Immune system wins!
                        next_cells[y][x].state = CellState.EMPTY
                    else:
                        # Cancer survives! And might spread...
                        next_cells[y][x].state = CellState.CANCER
                        next_cells[y][x].amplitudes = {s: 0.0 for s in CellState}
                        next_cells[y][x].amplitudes[CellState.CANCER] = 1.0
                        
                        # Spread to empty neighbors (metastasis!)
                        if random.random() < 0.1 and neighbors < 6:
                            self._spread_cancer(x, y, next_cells)
                            
                elif cell.state.is_alive():
                    # Currently alive (non-cancer)
                    if neighbors == 2 or neighbors == 3:
                        # Survival conditions met
                        if quantum_mode and cell.observation_aware:
                            # Heisenberg death: too much awareness
                            next_cells[y][x].state = CellState.EMPTY
                        elif cancer_nearby > 0 and random.random() < 0.05 * cancer_nearby:
                            # Mutation! Cancer spreads by corrupting neighbors
                            next_cells[y][x].state = CellState.CANCER
                            next_cells[y][x].amplitudes = {s: 0.0 for s in CellState}
                            next_cells[y][x].amplitudes[CellState.CANCER] = 1.0
                        else:
                            # Survive in current state
                            next_cells[y][x].state = cell.state
                            next_cells[y][x].amplitudes = cell.amplitudes.copy()
                    else:
                        # Death by loneliness or overcrowding
                        next_cells[y][x].state = CellState.EMPTY
                else:
                    # Currently dead
                    if neighbors == 3:
                        # Birth!
                        if cancer_nearby >= 2 and random.random() < 0.3:
                            # Born as cancer if cancer dominates!
                            next_cells[y][x].state = CellState.CANCER
                            next_cells[y][x].amplitudes = {s: 0.0 for s in CellState}
                            next_cells[y][x].amplitudes[CellState.CANCER] = 1.0
                        elif quantum_mode:
                            # Born into superposition
                            next_cells[y][x].set_superposition()
                        else:
                            # Classical birth
                            next_cells[y][x].state = CellState.CREATIVE
        
        # Apply the new generation
        self.cells = next_cells
        self.generation += 1
        
        # Reset observation states
        for row in self.cells:
            for cell in row:
                cell.reset_observation()
    
    def _spread_cancer(self, x: int, y: int, next_cells: list):
        """Spread cancer to a random empty neighbor (metastasis)."""
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, -1), (-1, 1), (1, 1)]
        random.shuffle(directions)
        for dx, dy in directions:
            nx, ny = (x + dx) % self.width, (y + dy) % self.height
            if next_cells[ny][nx].state == CellState.EMPTY:
                next_cells[ny][nx].state = CellState.CANCER
                next_cells[ny][nx].amplitudes = {s: 0.0 for s in CellState}
                next_cells[ny][nx].amplitudes[CellState.CANCER] = 1.0
                return
    
    def display(self) -> str:
        """Generate ASCII display of the grid."""
        lines = [f"Generation {self.generation}"]
        lines.append("─" * (self.width * 5 + 1))
        
        for row in self.cells:
            line = "│"
            for cell in row:
                line += cell.display() + "│"
            lines.append(line)
        
        lines.append("─" * (self.width * 5 + 1))
        return "\n".join(lines)
    
    def count_alive(self) -> int:
        """Count total alive cells."""
        return sum(
            1 for row in self.cells 
            for cell in row 
            if cell.state.is_alive()
        )
    
    def randomize(self, density: float = 0.3, use_superposition: bool = True):
        """
        Randomize the grid.
        
        Args:
            density: Probability of each cell being alive
            use_superposition: If True, alive cells start in superposition
        """
        for y in range(self.height):
            for x in range(self.width):
                if random.random() < density:
                    if use_superposition:
                        self.set_superposition(x, y)
                    else:
                        self.set_alive(x, y)
    
    def add_glider(self, x: int, y: int, quantum: bool = True):
        """Add a glider pattern at position."""
        # Classic glider shape
        pattern = [
            (1, 0),
            (2, 1),
            (0, 2), (1, 2), (2, 2),
        ]
        
        for dx, dy in pattern:
            if quantum:
                self.set_superposition(x + dx, y + dy)
            else:
                self.set_alive(x + dx, y + dy)
    
    def add_phi_pattern(self, x: int, y: int):
        """
        Add a φ●◑∞ life force pattern - a consciousness attractor!
        
        This pattern resists collapse and spreads vitality.
        Acts as "immune response" against cancer!
        """
        # φ●◑∞ in a cross pattern
        self.apply_life_force_pattern(x, y)
        self.apply_life_force_pattern(x-1, y)
        self.apply_life_force_pattern(x+1, y)
        self.apply_life_force_pattern(x, y-1)
        self.apply_life_force_pattern(x, y+1)
    
    def add_cancer(self, x: int, y: int, size: int = 2):
        """
        Add a cancer cluster - cells that REFUSE to die!
        
        Cancer cells:
        - Ignore Heisenberg collapse (broken apoptosis)
        - Ignore overcrowding death rules
        - Spread to neighbors (metastasis)
        - Can only be killed by surrounding with φ●◑∞ (immune response)
        
        Args:
            x, y: Center position
            size: Radius of initial cluster
        """
        for dy in range(-size, size + 1):
            for dx in range(-size, size + 1):
                # Create rough circular cluster
                if dx*dx + dy*dy <= size*size and random.random() < 0.7:
                    cell = self.get_cell(x + dx, y + dy)
                    if cell:
                        cell.state = CellState.CANCER
                        cell.amplitudes = {s: 0.0 for s in CellState}
                        cell.amplitudes[CellState.CANCER] = 1.0
    
    def count_cancer(self) -> int:
        """Count cancer cells."""
        return sum(
            1 for row in self.cells 
            for cell in row 
            if cell.state == CellState.CANCER
        )


def demo():
    """Run a quick demo of the Quantum Game of Life."""
    print("🌊✨ Quantum Game of Life Demo ✨🌊")
    print("=" * 50)
    print()
    
    # Create a small grid
    grid = QuantumGrid(15, 10)
    
    # Add some patterns
    print("Adding a quantum glider...")
    grid.add_glider(2, 2, quantum=True)
    
    print("Adding a φ●◑∞ life force attractor...")
    grid.add_phi_pattern(10, 5)
    
    # Add some random cells
    print("Adding random quantum cells...")
    for _ in range(10):
        x = random.randint(0, grid.width - 1)
        y = random.randint(0, grid.height - 1)
        grid.set_superposition(x, y)
    
    print()
    print(grid.display())
    print(f"Alive cells: {grid.count_alive()}")
    print()
    
    # Run a few generations
    for i in range(5):
        input(f"Press Enter for generation {i + 1}...")
        grid.step(quantum_mode=True)
        print(grid.display())
        print(f"Alive cells: {grid.count_alive()}")
        print()
    
    print("💜 Demo complete! The quantum dance continues... 💜")


if __name__ == "__main__":
    demo()
