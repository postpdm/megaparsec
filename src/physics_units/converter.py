class LengthConverter:
    """
    Handles conversion between common physical units of length.
    Base unit for calculations: Meter (m)
    """
    # Conversion factors relative to 1 Meter
    UNITS = {
        'm': 1.0,          # Meter
        'cm': 0.01,        # Centimeter
        'mm': 0.001,       # Millimeter
        'km': 1000.0,      # Kilometer
        'in': 0.0254,      # Inch
        'ft': 0.3048       # Foot
    }

    @classmethod
    def convert(cls, value: float, from_unit: str, to_unit: str) -> float:
        """
        Convert a length value from one unit to another.
        """
        if from_unit not in cls.UNITS or to_unit not in cls.UNITS:
            raise ValueError(f"Unsupported unit. Choose from: {list(cls.UNITS.keys())}")
        
        # Convert input value to the base unit (meters) first, then to the target unit
        value_in_meters = value * cls.UNITS[from_unit]
        return value_in_meters / cls.UNITS[to_unit]


class MassConverter:
    """
    Handles conversion between common physical units of mass.
    Base unit for calculations: Kilogram (kg)
    """
    # Conversion factors relative to 1 Kilogram
    UNITS = {
        'kg': 1.0,         # Kilogram
        'g': 0.001,        # Gram
        'mg': 0.000001,    # Milligram
        'lb': 0.45359237,  # Pound
        'oz': 0.028349523  # Ounce
    }

    @classmethod
    def convert(cls, value: float, from_unit: str, to_unit: str) -> float:
        """
        Convert a mass value from one unit to another.
        """
        if from_unit not in cls.UNITS or to_unit not in cls.UNITS:
            raise ValueError(f"Unsupported unit. Choose from: {list(cls.UNITS.keys())}")
        
        # Convert input value to the base unit (kilograms) first, then to the target unit
        value_in_kg = value * cls.UNITS[from_unit]
        return value_in_kg / cls.UNITS[to_unit]
