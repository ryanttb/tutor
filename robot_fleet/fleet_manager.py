"""
Fleet Manager module for coordinating multiple robots.
"""

from typing import List, Dict, Optional
from robot_fleet.robot import Robot, RobotState
from robot_fleet.pallet import Pallet


class FleetManager:
    """
    Manages a fleet of robots and coordinates their activities.
    
    Attributes:
        robots: Dictionary mapping robot IDs to Robot objects
        pallets: Dictionary mapping pallet IDs to Pallet objects
        docks: Dictionary mapping dock IDs to availability status
    """
    
    def __init__(self):
        """Initialize an empty fleet manager."""
        self.robots: Dict[str, Robot] = {}
        self.pallets: Dict[str, Pallet] = {}
        self.docks: Dict[str, bool] = {}  # True = available, False = occupied
    
    def add_robot(self, robot_id: str, initial_location: str = "warehouse") -> Robot:
        """
        Add a new robot to the fleet.
        
        Args:
            robot_id: Unique identifier for the robot
            initial_location: Starting location of the robot
            
        Returns:
            The newly created Robot object
        """
        if robot_id in self.robots:
            raise ValueError(f"Robot with ID {robot_id} already exists")
        
        robot = Robot(robot_id, initial_location)
        self.robots[robot_id] = robot
        return robot
    
    def add_pallet(self, pallet_id: str, contents: Optional[str] = None) -> Pallet:
        """
        Add a new pallet to the system.
        
        Args:
            pallet_id: Unique identifier for the pallet
            contents: Optional description of pallet contents
            
        Returns:
            The newly created Pallet object
        """
        if pallet_id in self.pallets:
            raise ValueError(f"Pallet with ID {pallet_id} already exists")
        
        pallet = Pallet(pallet_id, contents)
        self.pallets[pallet_id] = pallet
        return pallet
    
    def register_dock(self, dock_id: str) -> None:
        """
        Register a loading dock in the system.
        
        Args:
            dock_id: Unique identifier for the dock
        """
        self.docks[dock_id] = True  # Initially available
    
    def assign_pallet_to_robot(self, robot_id: str, pallet_id: str) -> bool:
        """
        Assign a pallet to a robot.
        
        Args:
            robot_id: ID of the robot
            pallet_id: ID of the pallet
            
        Returns:
            True if assignment successful, False otherwise
        """
        if robot_id not in self.robots:
            raise ValueError(f"Robot {robot_id} not found")
        
        if pallet_id not in self.pallets:
            raise ValueError(f"Pallet {pallet_id} not found")
        
        robot = self.robots[robot_id]
        pallet = self.pallets[pallet_id]
        
        return robot.assign_pallet(pallet)
    
    def get_available_dock(self) -> Optional[str]:
        """
        Find an available loading dock.
        
        Returns:
            Dock ID if available, None otherwise
        """
        for dock_id, is_available in self.docks.items():
            if is_available:
                return dock_id
        return None
    
    def assign_robot_to_dock(self, robot_id: str, dock_id: str) -> bool:
        """
        Assign a robot to a loading dock.
        
        Args:
            robot_id: ID of the robot
            dock_id: ID of the dock
            
        Returns:
            True if assignment successful, False otherwise
        """
        if robot_id not in self.robots:
            raise ValueError(f"Robot {robot_id} not found")
        
        if dock_id not in self.docks:
            raise ValueError(f"Dock {dock_id} not found")
        
        if not self.docks[dock_id]:
            return False  # Dock is occupied
        
        robot = self.robots[robot_id]
        robot.start_moving_to_dock(dock_id)
        return True
    
    def get_robots_by_state(self, state: RobotState) -> List[Robot]:
        """
        Get all robots in a specific state.
        
        Args:
            state: The robot state to filter by
            
        Returns:
            List of robots in that state
        """
        return [robot for robot in self.robots.values() if robot.state == state]
    
    def get_fleet_status(self) -> Dict[str, int]:
        """
        Get a summary of fleet status.
        
        Returns:
            Dictionary with counts of robots in each state
        """
        status = {}
        for state in RobotState:
            status[state.value] = len(self.get_robots_by_state(state))
        return status
    
    def __repr__(self) -> str:
        """String representation of the fleet manager."""
        return f"FleetManager(robots={len(self.robots)}, pallets={len(self.pallets)}, docks={len(self.docks)})"
