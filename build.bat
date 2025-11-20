@echo off
echo ===============================
echo  Auto Shutdown - Build Script
echo ===============================
echo.

echo Eliminazione cartelle precedenti...

REM Cancella la cartella dist
if exist "dist" (
    rmdir /s /q "dist"
    echo - dist rimossa
) else (
    echo - dist non presente
)

REM Cancella la cartella build
if exist "build" (
    rmdir /s /q "build"
    echo - build rimossa
) else (
    echo - build non presente
)

REM Cancella il file .spec
if exist "Sleep Schedule.spec" (
    del /q "Sleep Schedule.spec"
    echo - Sleep Schedule.spec rimosso
) else (
    echo - Sleep Schedule.spec non presente
)

echo.
echo Compilazione in corso...
py -m PyInstaller --clean --onefile --windowed --icon=icon-dark.ico --name "Sleep Schedule" launcher.py

echo.
echo ================================
echo      COMPILAZIONE COMPLETATA
echo ================================
echo.
echo Il file EXE e' stato generato in:
echo   .\dist\Sleep Schedule.exe
echo.
pause
