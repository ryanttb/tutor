"""
Pallet module for managing pallet objects.
"""

from typing import Optional


class Pallet:
    """
    Represents a pallet that can be moved by robots.
    
    Attributes:
        pallet_id: Unique identifier for the pallet
        is_loaded: Whether the pallet has been loaded with packages
        contents: Optional description of pallet contents
    """
    
    def __init__(self, pallet_id: str, contents: Optional[str] = None):
        """
        Initialize a new pallet.
        
        Args:
            pallet_id: Unique identifier for this pallet
            contents: Optional description of what's on the pallet
        """
        self.pallet_id = pallet_id
        self.is_loaded = False
        self.contents = contents
    
    def mark_as_loaded(self) -> None:
        """Mark this pallet as loaded with packages."""
        self.is_loaded = True
    
    def __repr__(self) -> str:
        """String representation of the pallet."""
        status = "loaded" if self.is_loaded else "empty"
        return f"Pallet({self.pallet_id}, status={status})"
