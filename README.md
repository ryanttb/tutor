# Robot Fleet Management Package

A Python package for managing a fleet of pallet-moving robots in a warehouse environment.

## Package Structure

```
robot_fleet/
├── __init__.py          # Package initialization and exports
├── robot.py             # Robot class and RobotState enum
├── pallet.py            # Pallet class
└── fleet_manager.py     # FleetManager class for coordination
```

## Key Python Concepts Demonstrated

### 1. Package Structure
- `__init__.py` files make directories into Python packages
- The `__init__.py` file can control what gets imported with `from package import *`
- Use `__all__` to explicitly define public API

### 2. Classes and Objects
- Class definitions with `class ClassName:`
- `__init__` method for initialization
- Instance attributes (e.g., `self.robot_id`)
- Type hints for better code clarity

### 3. Enums
- `Enum` class for representing fixed sets of values
- Useful for state machines (like robot states)

### 4. Type Hints
- `from typing import Optional, List, Dict`
- Helps with IDE autocomplete and catching errors
- `Optional[Type]` means the value can be `Type` or `None`

### 5. Docstrings
- Triple-quoted strings for documentation
- Can be accessed with `help()` or `.__doc__`

### 6. Magic Methods
- `__repr__()` for string representation
- `__init__()` for initialization

## Usage Example

```python
from robot_fleet import Robot, Pallet, FleetManager

# Create a fleet manager
manager = FleetManager()

# Add robots and pallets
robot = manager.add_robot("R001")
pallet = manager.add_pallet("P001")

# Assign pallet to robot
manager.assign_pallet_to_robot("R001", "P001")

# Check robot state
print(robot.state)  # RobotState.MOVING_TO_DOCK
```

## Running the Example

```bash
python example_usage.py
```

## Python Syntax Reminders

### Class Definition
```python
class MyClass:
    def __init__(self, param: str):
        self.param = param
```

### Type Hints
```python
def method(self, param: str) -> bool:
    return True
```

### Optional Types
```python
from typing import Optional

def method(self) -> Optional[str]:
    return None  # or return a string
```

### Enums
```python
from enum import Enum

class State(Enum):
    STATE1 = "state1"
    STATE2 = "state2"
```

### Dictionary Operations
```python
my_dict = {}
my_dict["key"] = "value"
if "key" in my_dict:
    value = my_dict["key"]
```

### List Comprehensions
```python
filtered = [item for item in list if condition]
```

## Installation

No external dependencies required (uses only Python standard library).

```bash
# If you want to make it installable (optional)
pip install -e .
```
