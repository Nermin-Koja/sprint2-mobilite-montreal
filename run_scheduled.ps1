Set-Location "C:\Users\Nermin\Desktop\AIFC\HW(2)\sprint2_complete_draft"
New-Item -ItemType Directory -Force data\logs | Out-Null
$log = "data\logs\scheduled_run.log"
Add-Content $log ("=== " + (Get-Date -Format "yyyy-MM-dd HH:mm:ss") + " start: " + ($args -join " "))
$env:PYTHONIOENCODING = "utf-8"
& ".\.venv\Scripts\python.exe" -m src.run_pipeline @args 2>&1 | Add-Content $log
$code = $LASTEXITCODE
Add-Content $log ("=== exit code: " + $code)
exit $code