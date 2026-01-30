"""
Robot Fleet Management Package

A package for managing a fleet of pallet-moving robots in a warehouse.
"""

from robot_fleet.robot import Robot, RobotState
from robot_fleet.pallet import Pallet
from robot_fleet.fleet_manager import FleetManager

__version__ = "0.1.0"
__all__ = ["Robot", "RobotState", "Pallet", "FleetManager"]
