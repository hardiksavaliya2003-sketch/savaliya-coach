@echo off
title SAVALIYA Assessment Portal
cd /d "%~dp0"
echo Starting SAVALIYA Assessment Portal...
echo.
streamlit run app.py
pause
