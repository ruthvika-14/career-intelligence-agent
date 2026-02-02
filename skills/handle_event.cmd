@echo off

REM Check event type passed by Moltbot
if "%1"=="career.market.snapshot" (
  python "%~dp0career_market_snapshot.py"
)
