# Quick Commands for DA3 Testing Demo

## Prerequisites
Make sure you're in the project directory with the virtual environment activated:
```powershell
cd "C:\Users\kmohn\New folder\SW_Project"
```

## 1. Unit Testing (Screenshot 1)
```powershell
& ".\.venv\Scripts\python.exe" -m pytest tests/ -v
```
**Expected**: Shows 5 passed, 4 failed, 4 skipped tests

## 2. Coverage Report (Screenshot 2)
```powershell
& ".\.venv\Scripts\python.exe" -m pytest tests/ --cov=services --cov-report=html --cov-report=term
```
**Expected**: Shows 26% coverage, generates HTML report

## 3. Open Coverage HTML (Screenshot 3)
```powershell
start htmlcov/index.html
```
**Expected**: Opens detailed coverage report in browser

## 4. Test Only Main Host (Screenshot 4)
```powershell
& ".\.venv\Scripts\python.exe" -m pytest tests/test_main_host.py -v
```
**Expected**: Shows all 4 main_host tests passing

## 5. Integration Tests (Screenshot 5 - Optional)
**First start services:**
```powershell
docker-compose up -d
```
**Then run integration tests:**
```powershell
& ".\.venv\Scripts\python.exe" -m pytest tests/test_integration.py -v
```
**Expected**: Tests should pass if services are running

## 6. View Test Structure (Screenshot 6)
```powershell
tree tests /F
```
**Expected**: Shows organized test file structure

## Notes for Screenshots:
- Make sure terminal is wide enough to show full output
- Each command should be run separately for clear screenshots
- The coverage HTML report provides the best visual for the assignment
- Integration tests require Docker services to be running
- Main host tests (Screenshot 4) show 100% success rate for core API