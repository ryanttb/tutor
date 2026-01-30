"""
Robot module for managing individual robot states and behaviors.
"""

from enum import Enum
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from robot_fleet.pallet import Pallet


class RobotState(Enum):
    """Enumeration of possible robot states."""
    GETTING_EMPTY_PALLET = "getting_empty_pallet"
    MOVING_TO_DOCK = "moving_to_dock"
    WAITING_FOR_DOCK = "waiting_for_dock"
    LOADING_AT_DOCK = "loading_at_dock"
    MOVING_TO_SHIPPING = "moving_to_shipping"


class Robot:
    """
    Represents a single pallet-moving robot.
    
    Attributes:
        robot_id: Unique identifier for the robot
        state: Current state of the robot
        pallet: The pallet currently being handled (None if empty)
        current_location: Current location identifier
    """
    
    def __init__(self, robot_id: str, initial_location: str = "warehouse"):
        """
        Initialize a new robot.
        
        Args:
            robot_id: Unique identifier for this robot
            initial_location: Starting location of the robot
        """
        self.robot_id = robot_id
        self.state = RobotState.GETTING_EMPTY_PALLET
        self.pallet: Optional['Pallet'] = None
        self.current_location = initial_location
    
    def assign_pallet(self, pallet: 'Pallet') -> bool:
        """
        Assign a pallet to this robot.
        
        Args:
            pallet: The pallet to assign
            
        Returns:
            True if assignment successful, False otherwise
        """
        if self.pallet is not None:
            return False  # Robot already has a pallet
        
        if self.state != RobotState.GETTING_EMPTY_PALLET:
            return False  # Robot not in correct state
        
        self.pallet = pallet
        self.state = RobotState.MOVING_TO_DOCK
        return True
    
    def start_moving_to_dock(self, dock_id: str) -> None:
        """Start moving toward a loading dock."""
        if self.pallet is None:
            raise ValueError("Robot must have a pallet before moving to dock")
        
        self.state = RobotState.MOVING_TO_DOCK
        self.current_location = f"en_route_to_{dock_id}"
    
    def arrive_at_dock(self, dock_id: str) -> None:
        """Robot arrives at the loading dock."""
        self.current_location = dock_id
        self.state = RobotState.WAITING_FOR_DOCK
    
    def start_loading(self) -> None:
        """Begin loading process at the dock."""
        if self.state != RobotState.WAITING_FOR_DOCK:
            raise ValueError("Robot must be waiting at dock before loading")
        
        self.state = RobotState.LOADING_AT_DOCK
    
    def finish_loading(self) -> None:
        """Complete loading and mark pallet as full."""
        if self.pallet is None:
            raise ValueError("Robot must have a pallet to finish loading")
        
        self.pallet.mark_as_loaded()
        self.state = RobotState.MOVING_TO_SHIPPING
        self.current_location = "en_route_to_shipping"
    
    def arrive_at_shipping(self) -> None:
        """Robot arrives at shipping area and unloads pallet."""
        if self.pallet is None:
            raise ValueError("Robot must have a pallet to unload")
        
        self.pallet = None
        self.state = RobotState.GETTING_EMPTY_PALLET
        self.current_location = "shipping_area"
    
    def __repr__(self) -> str:
        """String representation of the robot."""
        pallet_status = f"with pallet {self.pallet.pallet_id}" if self.pallet else "no pallet"
        return f"Robot({self.robot_id}, state={self.state.value}, {pallet_status}, location={self.current_location})"
