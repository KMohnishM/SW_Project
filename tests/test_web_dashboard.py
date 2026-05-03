"""
Unit tests for web dashboard routes
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

import pytest

# Mock the models to avoid SQLAlchemy import issues during testing
sys.modules['models.user'] = type(sys)('models.user')
sys.modules['models.patient'] = type(sys)('models.patient')

# Mock the required classes
class MockUser:
    @staticmethod
    def query():
        pass

class MockUserSession:
    pass

class MockPatient:
    pass

class MockPatientVitalSign:
    pass

class MockPatientLocation:
    pass

class MockPatientMedicalHistory:
    pass

# Add mocked classes to the modules
sys.modules['models.user'].User = MockUser
sys.modules['models.user'].UserSession = MockUserSession
sys.modules['models.patient'].Patient = MockPatient
sys.modules['models.patient'].PatientVitalSign = MockPatientVitalSign
sys.modules['models.patient'].PatientLocation = MockPatientLocation
sys.modules['models.patient'].PatientMedicalHistory = MockPatientMedicalHistory

# Mock the routes modules
sys.modules['routes.auth'] = type(sys)('routes.auth')
sys.modules['routes.patients'] = type(sys)('routes.patients')
sys.modules['routes.main'] = type(sys)('routes.main')

# Add mock blueprints
class MockBlueprint:
    def __init__(self, name, import_name):
        self.name = name
        self.import_name = import_name
    
    def register(self, app, options):
        pass

sys.modules['routes.auth'].auth = MockBlueprint('auth', 'auth')
sys.modules['routes.patients'].patients = MockBlueprint('patients', 'patients') 
sys.modules['routes.main'].main = MockBlueprint('main', 'main')

from services.web_dashboard.app import app

@pytest.fixture
def client():
    """Create test client"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index_route(client):
    """Test the main index route"""
    response = client.get('/')
    assert response.status_code in [200, 302]  # Either OK or redirect to login

def test_patients_route(client):
    """Test patients listing route"""
    response = client.get('/patients')
    # May redirect to login if authentication required
    assert response.status_code in [200, 302, 401]

def test_login_page(client):
    """Test login page loads"""
    response = client.get('/login')
    assert response.status_code == 200
    assert b'login' in response.data.lower()

def test_register_page(client):
    """Test registration page loads"""
    response = client.get('/register')
    assert response.status_code == 200
    assert b'register' in response.data.lower()

def test_invalid_route(client):
    """Test 404 for invalid routes"""
    response = client.get('/nonexistent-route')
    assert response.status_code == 404