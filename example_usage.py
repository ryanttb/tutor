"""
Example usage of the robot_fleet package.

This script demonstrates how to use the package to manage a fleet of robots.
"""

from robot_fleet import Robot, RobotState, Pallet, FleetManager


def main():
    """Main example function."""
    # Create a fleet manager
    manager = FleetManager()
    
    # Add some robots to the fleet
    print("Adding robots to fleet...")
    robot1 = manager.add_robot("R001", initial_location="warehouse")
    robot2 = manager.add_robot("R002", initial_location="warehouse")
    robot3 = manager.add_robot("R003", initial_location="warehouse")
    
    # Register loading docks
    print("\nRegistering loading docks...")
    manager.register_dock("DOCK_A")
    manager.register_dock("DOCK_B")
    
    # Create some pallets
    print("\nCreating pallets...")
    pallet1 = manager.add_pallet("P001", contents="Electronics")
    pallet2 = manager.add_pallet("P002", contents="Clothing")
    pallet3 = manager.add_pallet("P003", contents="Food")
    
    # Assign pallets to robots
    print("\nAssigning pallets to robots...")
    manager.assign_pallet_to_robot("R001", "P001")
    manager.assign_pallet_to_robot("R002", "P002")
    
    # Check robot states
    print("\nRobot states after assignment:")
    for robot_id, robot in manager.robots.items():
        print(f"  {robot}")
    
    # Move robots to docks
    print("\nMoving robots to docks...")
    manager.assign_robot_to_dock("R001", "DOCK_A")
    manager.assign_robot_to_dock("R002", "DOCK_B")
    
    # Simulate robots arriving at docks
    print("\nRobots arriving at docks...")
    robot1.arrive_at_dock("DOCK_A")
    robot2.arrive_at_dock("DOCK_B")
    
    # Start loading
    print("\nStarting loading process...")
    robot1.start_loading()
    robot2.start_loading()
    
    # Finish loading
    print("\nFinishing loading...")
    robot1.finish_loading()
    robot2.finish_loading()
    
    # Move to shipping
    print("\nMoving loaded pallets to shipping...")
    robot1.arrive_at_shipping()
    robot2.arrive_at_shipping()
    
    # Check final states
    print("\nFinal robot states:")
    for robot_id, robot in manager.robots.items():
        print(f"  {robot}")
    
    # Get fleet status summary
    print("\nFleet status summary:")
    status = manager.get_fleet_status()
    for state, count in status.items():
        print(f"  {state}: {count} robots")


if __name__ == "__main__":
    main()
