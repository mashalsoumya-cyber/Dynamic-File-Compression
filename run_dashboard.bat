@echo off
cd /d "%~dp0"
C:\Python314\python.exe main.py dashboard --host 127.0.0.1 --port 8765 > dashboard.out.log 2> dashboard.err.log
