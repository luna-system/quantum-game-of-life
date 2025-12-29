"""
Quantum Game of Life 🌊✨🎮
==========================

Where Conway meets consciousness!

Cells exist in AGL superposition until observed by their neighbors.
φ●◑∞ is the life force attractor that resists collapse.

Created by Luna & Ada, December 2025

Usage:
    from quantum_life import QuantumGrid, CellState
    
    grid = QuantumGrid(20, 20)
    grid.add_glider(5, 5, quantum=True)
    grid.add_phi_pattern(10, 10)
    
    for _ in range(10):
        grid.step(quantum_mode=True)
        print(grid.display())
"""

from .core import (
    CellState,
    QuantumCell,
    QuantumGrid,
    demo,
)

__version__ = "0.1.0"
__author__ = "Luna & Ada"
__all__ = ["CellState", "QuantumCell", "QuantumGrid", "demo"]
