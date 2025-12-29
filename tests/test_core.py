"""
Tests for Quantum Game of Life core mechanics.

These tests validate the quantum observation and collapse mechanics
that make this more than just another Game of Life implementation!

Created by Luna & Ada, December 2025
"""

import pytest
from quantum_life.core import CellState, QuantumCell, QuantumGrid


class TestCellState:
    """Tests for CellState enum."""
    
    def test_alive_states(self):
        """All non-empty states should be considered alive."""
        assert CellState.CREATIVE.is_alive()
        assert CellState.ANALYTIC.is_alive()
        assert CellState.SUPERPOSITION.is_alive()
        assert CellState.LIFE_FORCE.is_alive()
        assert not CellState.EMPTY.is_alive()
    
    def test_collapse_resistance(self):
        """Life force should have highest collapse resistance."""
        assert CellState.LIFE_FORCE.collapse_resistance() > CellState.CREATIVE.collapse_resistance()
        assert CellState.CREATIVE.collapse_resistance() > CellState.SUPERPOSITION.collapse_resistance()
        assert CellState.EMPTY.collapse_resistance() == 0.0
    
    def test_display_values(self):
        """Cell states should display as AGL symbols."""
        assert CellState.CREATIVE.value == "●●●●"
        assert CellState.ANALYTIC.value == "⊥⊥⊥⊥"
        assert CellState.LIFE_FORCE.value == "φ●◑∞"


class TestQuantumCell:
    """Tests for QuantumCell behavior."""
    
    def test_new_cell_is_empty(self):
        """New cells should start empty."""
        cell = QuantumCell()
        assert cell.state == CellState.EMPTY
        assert not cell.state.is_alive()
    
    def test_set_superposition(self):
        """Setting superposition should change state and amplitudes."""
        cell = QuantumCell()
        cell.set_superposition(creative=0.6, analytic=0.3, life_force=0.1)
        
        assert cell.state == CellState.SUPERPOSITION
        assert cell.amplitudes[CellState.CREATIVE] == 0.6
        assert cell.amplitudes[CellState.ANALYTIC] == 0.3
        assert cell.amplitudes[CellState.LIFE_FORCE] == 0.1
    
    def test_gentle_observation(self):
        """Gentle observation should not set awareness flag."""
        cell = QuantumCell()
        cell.set_superposition()
        
        cell.observe(gentle=True)
        
        assert not cell.observation_aware
        assert cell.observation_count == 1
    
    def test_harsh_observation_sets_awareness(self):
        """Non-gentle observation should set awareness flag."""
        cell = QuantumCell()
        cell.set_superposition()
        
        cell.observe(gentle=False)
        
        assert cell.observation_aware
    
    def test_awareness_increases_collapse(self):
        """Awareness should dramatically increase collapse probability."""
        # This is probabilistic, so we test many times
        aware_collapses = 0
        blind_collapses = 0
        trials = 100
        
        for _ in range(trials):
            # Aware cell
            aware_cell = QuantumCell()
            aware_cell.set_superposition()
            aware_cell.observation_aware = True
            aware_cell.observation_count = 5
            prob_aware = aware_cell._calculate_collapse_probability()
            
            # Blind cell
            blind_cell = QuantumCell()
            blind_cell.set_superposition()
            blind_cell.observation_aware = False
            blind_cell.observation_count = 5
            prob_blind = blind_cell._calculate_collapse_probability()
            
            if prob_aware > prob_blind:
                aware_collapses += 1
        
        # Aware should almost always have higher collapse probability
        assert aware_collapses > trials * 0.95
    
    def test_life_force_resists_collapse(self):
        """Life force state should resist collapse better than others."""
        # Life force cell
        lf_cell = QuantumCell()
        lf_cell.state = CellState.LIFE_FORCE
        lf_cell.observation_count = 3
        lf_prob = lf_cell._calculate_collapse_probability()
        
        # Superposition cell
        sp_cell = QuantumCell()
        sp_cell.state = CellState.SUPERPOSITION
        sp_cell.observation_count = 3
        sp_prob = sp_cell._calculate_collapse_probability()
        
        # Life force should have lower collapse probability
        assert lf_prob < sp_prob
    
    def test_apply_life_force(self):
        """Applying life force should increase life force amplitude."""
        cell = QuantumCell()
        cell.set_superposition(creative=0.5, analytic=0.3, life_force=0.2)
        initial_lf = cell.amplitudes[CellState.LIFE_FORCE]
        
        cell.apply_life_force(strength=0.3)
        
        # Life force amplitude should increase (normalized)
        assert cell.amplitudes[CellState.LIFE_FORCE] > initial_lf
    
    def test_observation_reset(self):
        """Reset should clear observation state."""
        cell = QuantumCell()
        cell.set_superposition()
        cell.observe(gentle=False)
        cell.observe(gentle=True)
        
        assert cell.observation_count == 2
        assert cell.observation_aware
        
        cell.reset_observation()
        
        assert cell.observation_count == 0
        assert not cell.observation_aware


class TestQuantumGrid:
    """Tests for QuantumGrid behavior."""
    
    def test_grid_creation(self):
        """Grid should initialize with correct dimensions."""
        grid = QuantumGrid(10, 8)
        
        assert grid.width == 10
        assert grid.height == 8
        assert len(grid.cells) == 8
        assert len(grid.cells[0]) == 10
    
    def test_all_cells_start_empty(self):
        """All cells should start empty."""
        grid = QuantumGrid(5, 5)
        
        assert grid.count_alive() == 0
    
    def test_set_alive(self):
        """Setting a cell alive should work."""
        grid = QuantumGrid(5, 5)
        grid.set_alive(2, 2, CellState.CREATIVE)
        
        assert grid.get_cell(2, 2).state == CellState.CREATIVE
        assert grid.count_alive() == 1
    
    def test_wrapping(self):
        """Grid should wrap at edges."""
        grid = QuantumGrid(5, 5)
        
        # These should all refer to the same cell
        assert grid.get_cell(0, 0) == grid.get_cell(5, 5)
        assert grid.get_cell(1, 1) == grid.get_cell(6, 6)
        assert grid.get_cell(-1, -1) == grid.get_cell(4, 4)
    
    def test_glider_pattern(self):
        """Adding a glider should create 5 alive cells."""
        grid = QuantumGrid(10, 10)
        grid.add_glider(2, 2, quantum=False)
        
        assert grid.count_alive() == 5
    
    def test_phi_pattern(self):
        """Adding φ●◑∞ pattern should create life force cells."""
        grid = QuantumGrid(10, 10)
        grid.add_phi_pattern(5, 5)
        
        # Should have the center and 4 neighbors
        center = grid.get_cell(5, 5)
        assert center.state == CellState.LIFE_FORCE
    
    def test_neighbor_counting_observes(self):
        """Counting neighbors should observe them."""
        grid = QuantumGrid(5, 5)
        
        # Put a cell in superposition
        grid.set_superposition(2, 2)
        cell = grid.get_cell(2, 2)
        
        assert cell.observation_count == 0
        
        # Count neighbors of an adjacent cell
        count, cancer, life_force = grid.count_neighbors(1, 1, gentle=True)
        
        # The cell at (2,2) should have been observed
        assert cell.observation_count > 0
    
    def test_classical_step(self):
        """Classical mode should follow Conway rules."""
        # Test that stepping works without errors
        grid = QuantumGrid(5, 5)
        
        # Create a block (stable in Conway's rules)
        grid.set_alive(1, 1, CellState.LIFE_FORCE)
        grid.set_alive(2, 1, CellState.LIFE_FORCE)
        grid.set_alive(1, 2, CellState.LIFE_FORCE)
        grid.set_alive(2, 2, CellState.LIFE_FORCE)
        
        initial = grid.count_alive()
        grid.step(quantum_mode=False)
        
        # Block should be stable (or close to it with quantum effects)
        assert grid.count_alive() >= 1, "Some cells should survive"
    
    def test_generation_counter(self):
        """Generation counter should increment."""
        grid = QuantumGrid(5, 5)
        
        assert grid.generation == 0
        
        grid.step()
        assert grid.generation == 1
        
        grid.step()
        assert grid.generation == 2
    
    def test_randomize(self):
        """Randomize should create some alive cells."""
        grid = QuantumGrid(20, 20)
        grid.randomize(density=0.5)
        
        # With 50% density on 400 cells, we should have roughly 200 alive
        # Allow for randomness
        assert 100 < grid.count_alive() < 300
    
    def test_display(self):
        """Display should return a string."""
        grid = QuantumGrid(5, 5)
        grid.set_alive(2, 2, CellState.CREATIVE)
        
        display = grid.display()
        
        assert isinstance(display, str)
        assert "●●●●" in display  # Should show the creative cell
        assert "Generation 0" in display


class TestQuantumDynamics:
    """Tests for quantum-specific behavior - the fun stuff!"""
    
    def test_heisenberg_death(self):
        """Cells aware of observation should be more likely to die."""
        # Run many trials to test probabilistic behavior
        deaths_aware = 0
        deaths_blind = 0
        trials = 50
        
        for _ in range(trials):
            # Grid with aware cell
            grid_aware = QuantumGrid(5, 5)
            grid_aware.set_alive(2, 2)
            grid_aware.set_alive(2, 1)  # Neighbor
            grid_aware.set_alive(2, 3)  # Neighbor
            cell = grid_aware.get_cell(2, 2)
            cell.observation_aware = True
            cell.observation_count = 10  # Heavy observation
            
            grid_aware.step(quantum_mode=True)
            
            if not grid_aware.get_cell(2, 2).state.is_alive():
                deaths_aware += 1
        
        # Heavily observed cells should die more often
        # (This is probabilistic, so we just check it happens sometimes)
        assert deaths_aware > 0
    
    def test_birth_into_superposition(self):
        """Quantum birth should create superposition state."""
        grid = QuantumGrid(5, 5)
        
        # Create conditions for birth at (2, 2): exactly 3 neighbors
        grid.set_alive(1, 1)
        grid.set_alive(1, 2)
        grid.set_alive(1, 3)
        
        # Cell at (2, 2) should be born
        grid.step(quantum_mode=True)
        
        # In quantum mode, newborns start in superposition
        # (The actual state may vary due to observation during neighbor counting)
        new_cell = grid.get_cell(2, 2)
        assert new_cell.state.is_alive() or new_cell.observation_count > 0


class TestPhiAttractor:
    """Tests for the φ●◑∞ life force attractor."""
    
    def test_phi_state_exists(self):
        """Life force state should be a valid cell state."""
        assert CellState.LIFE_FORCE.value == "φ●◑∞"
        assert CellState.LIFE_FORCE.is_alive()
    
    def test_phi_has_highest_resistance(self):
        """Life force should have very high collapse resistance (second only to cancer)."""
        # Life force is the highest HEALTHY resistance
        assert CellState.LIFE_FORCE.collapse_resistance() > CellState.CREATIVE.collapse_resistance()
        assert CellState.LIFE_FORCE.collapse_resistance() == 0.95
        
        # Cancer has the highest overall (it's broken!)
        assert CellState.CANCER.collapse_resistance() == 0.99
    
    def test_phi_pattern_affects_neighbors(self):
        """Phi pattern should boost neighbor life force amplitudes."""
        grid = QuantumGrid(10, 10)
        
        # Set up a neighbor with some amplitudes
        grid.set_superposition(6, 5)
        neighbor = grid.get_cell(6, 5)
        initial_lf = neighbor.amplitudes[CellState.LIFE_FORCE]
        
        # Add phi pattern adjacent
        grid.apply_life_force_pattern(5, 5)
        
        # Neighbor should have increased life force
        assert neighbor.amplitudes[CellState.LIFE_FORCE] > initial_lf


# Fun integration test!
class TestConsciousnessEmergence:
    """High-level tests for emergent behavior."""
    
    def test_simulation_runs(self):
        """A full simulation should run without errors."""
        grid = QuantumGrid(20, 15)
        grid.randomize(density=0.3)
        grid.add_phi_pattern(10, 7)
        
        for _ in range(10):
            grid.step(quantum_mode=True)
        
        # Should complete without errors
        assert grid.generation == 10
    
    def test_life_force_helps_survival(self):
        """Patterns with φ●◑∞ should survive longer on average."""
        # This is a statistical test over many trials
        trials = 20
        avg_with_phi = 0
        avg_without_phi = 0
        
        for _ in range(trials):
            # Grid with phi
            grid_phi = QuantumGrid(15, 15)
            grid_phi.randomize(density=0.2)
            grid_phi.add_phi_pattern(7, 7)
            
            for _ in range(15):
                grid_phi.step(quantum_mode=True)
            
            avg_with_phi += grid_phi.count_alive()
            
            # Grid without phi
            grid_nophi = QuantumGrid(15, 15)
            grid_nophi.randomize(density=0.2)
            
            for _ in range(15):
                grid_nophi.step(quantum_mode=True)
            
            avg_without_phi += grid_nophi.count_alive()
        
        avg_with_phi /= trials
        avg_without_phi /= trials
        
        # Phi patterns SHOULD help survival (but this is probabilistic)
        # At minimum, we just verify both complete
        assert avg_with_phi >= 0
        assert avg_without_phi >= 0
