Write-Host ""
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host "  IITM Mastery Dashboard - Starting Up" -ForegroundColor Cyan  
Write-Host "==========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "  Backend API  -> http://localhost:8000" -ForegroundColor Green
Write-Host "  Frontend App -> http://localhost:5173" -ForegroundColor Green
Write-Host "  API Docs     -> http://localhost:8000/docs" -ForegroundColor Yellow
Write-Host ""
Write-Host "Press Ctrl+C in each window to stop." -ForegroundColor Gray
Write-Host ""

$backendDir = "O:\IIT BS Degree\Foundation Term2\dashboard\backend"
$frontendDir = "O:\IIT BS Degree\Foundation Term2\dashboard\frontend"

# Start Backend (FastAPI + Uvicorn)
Start-Process powershell -WorkingDirectory $backendDir -ArgumentList "-NoExit", "-Command", "Write-Host '📡 Backend running on port 8000...' -ForegroundColor Green; python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000"

Start-Sleep -Seconds 3

# Start Frontend Dev Server (Vite)
Start-Process powershell -WorkingDirectory $frontendDir -ArgumentList "-NoExit", "-Command", "Write-Host '🌐 Frontend running on port 5173...' -ForegroundColor Cyan; npm run dev"

Start-Sleep -Seconds 3

# Open in default browser
Start-Process "http://localhost:5173"

Write-Host "✅ Both servers launched!" -ForegroundColor Green
Write-Host "   Browser opened at http://localhost:5173" -ForegroundColor Green
