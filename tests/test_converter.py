import pytest
# Import classes from the package
from physics_units.converter import LengthConverter, MassConverter

def test_length_conversion():
    """Test standard length conversions."""
    # 1 kilometer should be exactly 1000 meters
    assert LengthConverter.convert(1, "km", "m") == 1000.0
    
    # 100 centimeters should be exactly 1 meter
    assert LengthConverter.convert(100, "cm", "m") == 1.0
    
    # 12 inches is exactly 1 foot (using pytest.approx for floating-point comparison)
    assert LengthConverter.convert(12, "in", "ft") == pytest.approx(1.0)

def test_mass_conversion():
    """Test standard mass conversions."""
    # 1 kilogram should be exactly 1000 grams
    assert MassConverter.convert(1, "kg", "g") == 1000.0
    
    # 1 pound to kilograms check
    assert MassConverter.convert(1, "lb", "kg") == pytest.approx(0.45359237)

def test_invalid_units():
    """Test that ValueError is raised when providing an invalid physical unit."""
    with pytest.raises(ValueError):
        # 'xyz' is not a valid length unit
        LengthConverter.convert(10, "m", "xyz")
        
    with pytest.raises(ValueError):
        # 'ton' is not registered in MassConverter yet
        MassConverter.convert(5, "ton", "kg")
