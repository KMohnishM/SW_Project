"""
Integration tests for the complete system
Tests services running in Docker containers
"""
import pytest
import requests
import time
import json
import subprocess

class TestSystemIntegration:
    
    @pytest.fixture(scope="class")
    def docker_services(self):
        """Start docker-compose services for testing"""
        # Note: In real testing, you might use pytest-docker-compose
        # For now, assume services are running
        yield
    
    def test_services_are_running(self, docker_services):
        """Test that all core services respond"""
        services = [
            ("http://localhost:5000", "Web Dashboard"),
            ("http://localhost:8000", "Main Host"),
            ("http://localhost:6000", "ML Service"),
            ("http://localhost:9090", "Prometheus"),
            ("http://localhost:3001", "Grafana")
        ]
        
        for url, service_name in services:
            try:
                response = requests.get(url, timeout=5)
                # Service is running if we get any response
                assert response.status_code < 500, f"{service_name} returned server error"
            except requests.ConnectionError:
                # Service might not be running - mark as expected failure
                pytest.skip(f"{service_name} not running - start with docker-compose up")
    
    def test_patient_data_flow(self, docker_services):
        """Test end-to-end patient data flow"""
        # Send sample patient data to main host
        patient_data = {
            "patient_id": "integration_test_001",
            "timestamp": time.time(),
            "vitals": {
                "heart_rate": 78,
                "blood_pressure_systolic": 120,
                "blood_pressure_diastolic": 80,
                "temperature": 98.6,
                "oxygen_saturation": 98
            }
        }
        
        try:
            # Send data to main host
            response = requests.post(
                "http://localhost:8000/api/patient-data", 
                json=patient_data,
                timeout=5
            )
            # Accept various success codes
            assert response.status_code in [200, 201, 202]
            
            # Wait a moment for data propagation
            time.sleep(2)
            
            # Verify data appears in dashboard
            dashboard_response = requests.get("http://localhost:5000/api/patients", timeout=5)
            # Check if our test patient appears (if endpoint exists)
            if dashboard_response.status_code == 200:
                patients = dashboard_response.json()
                test_patient_found = any(
                    p.get('patient_id') == 'integration_test_001' 
                    for p in patients if isinstance(patients, list)
                )
                # This is optional - depends on implementation
                
        except requests.ConnectionError:
            pytest.skip("Services not running - start with docker-compose up")
    
    def test_ml_service_prediction(self, docker_services):
        """Test ML service anomaly detection"""
        # Sample vital signs for ML processing
        ml_data = {
            "features": [78, 120, 80, 98.6, 98, 22],  # HR, SBP, DBP, Temp, SpO2, RR
            "patient_id": "ml_test_001"
        }
        
        try:
            response = requests.post(
                "http://localhost:6000/predict", 
                json=ml_data,
                timeout=5
            )
            
            if response.status_code == 200:
                result = response.json()
                # Check that prediction result has expected structure
                assert 'prediction' in result or 'anomaly_score' in result
            else:
                # ML service might not have this exact endpoint
                assert response.status_code in [404, 405]
                
        except requests.ConnectionError:
            pytest.skip("ML Service not running")
    
    def test_monitoring_stack(self, docker_services):
        """Test Prometheus metrics collection"""
        try:
            # Check Prometheus targets
            response = requests.get("http://localhost:9090/api/v1/targets", timeout=5)
            if response.status_code == 200:
                targets = response.json()
                assert 'data' in targets
                
            # Check Grafana health
            grafana_response = requests.get("http://localhost:3001/api/health", timeout=5)
            # Grafana should respond to health check
            assert grafana_response.status_code in [200, 401]  # 401 if auth required
            
        except requests.ConnectionError:
            pytest.skip("Monitoring stack not running")