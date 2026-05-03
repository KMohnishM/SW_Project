"""
Configuration for pytest testing
"""

# Test configuration
pytest_plugins = []

# Test data directory
import os
TEST_DATA_DIR = os.path.join(os.path.dirname(__file__), 'test_data')

# Sample test data
SAMPLE_PATIENT_DATA = {
    "patient_id": "test_patient_001",
    "name": "John Doe",
    "age": 45,
    "vitals": {
        "heart_rate": 72,
        "blood_pressure": "120/80",
        "temperature": 98.6,
        "oxygen_saturation": 98
    }
}

SAMPLE_VITAL_READINGS = [
    {"timestamp": "2024-01-01T10:00:00Z", "heart_rate": 75, "temperature": 98.2},
    {"timestamp": "2024-01-01T10:15:00Z", "heart_rate": 78, "temperature": 98.4},
    {"timestamp": "2024-01-01T10:30:00Z", "heart_rate": 73, "temperature": 98.1},
]