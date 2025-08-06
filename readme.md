Hex Grid Simulation with Pygame
==============================

Description:
------------
An interactive hexagonal grid simulation featuring:
- Dynamic hexagonal grid generation with concentric rings
- Three-button control panel (Start/Stop/Refresh)
- Visual tracking of visited hexagons with color changes
- Random walk simulation across the grid
- Responsive UI with hover effects
- Customizable appearance and behavior

Files:
------
1. app.py - Main application file
2. hexagon.py - Core hexagon geometry and neighbor management
3. interactive_hex.py - Interactive rendering with highlighting
4. grid_generation.py - Hex grid creation logic
5. renderer_manager.py - Manages all hexagon renderers
6. simulation.py - Handles the random movement simulation
7. ui_controls.py - Manages UI buttons and interactions

Requirements:
-------------
- Python 3.x
- Pygame library

Installation:
------------
1. Clone this repository
2. Install required packages:
   pip install pygame

Usage:
------
Run the application with:
python app.py

Controls:
---------
Button Panel (left side of screen):
1. Start Button - Begins the random walk simulation
2. Stop Button - Pauses the simulation
3. Refresh Button - Resets the simulation to initial state

Features:
---------
- Configurable grid size and hexagon radius
- Dynamic color changes based on visit count
- Random walk simulation with adjustable speed
- Visual feedback for current position
- Numbered hexagons showing visit counts
- Responsive UI buttons with hover effects
- Clean separation between simulation and UI logic

Customization:
--------------
Modify these parameters in the code:
- Screen dimensions (screen_width, screen_height)
- Hexagon radius (hex_radius)
- Number of concentric rings (generations)
- Color scheme (colors dictionary)
- Simulation speed (move_interval in simulation.py)
- Button appearance (colors and sizes in ui_controls.py)

Simulation Behavior:
--------------------
- The simulation performs a random walk across the grid
- Each visited hexagon changes color and increments its visit count
- Hexagons become darker with more visits
- Newly visited hexagons get random bright colors
- Current position is highlighted in real-time

UI Features:
------------
- Buttons change color on mouse hover
- Clear visual feedback for button states
- Consistent styling with the grid visualization
- Responsive to user interactions

Technical Details:
------------------
- Uses hexagonal coordinate system for neighbor tracking
- Efficient rendering with Pygame
- Object-oriented design with separate concerns:
  * Grid generation (grid_generation.py)
  * Hexagon logic (hexagon.py)
  * Rendering (interactive_hex.py, renderer_manager.py)
  * Simulation (simulation.py)
  * UI controls (ui_controls.py)

License:
--------
[MIT License] - Feel free to use and modify this code

Author:
-------
Dmitry Chizhaev
github: https://github.com/LeoChizh