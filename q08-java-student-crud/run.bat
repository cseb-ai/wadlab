@echo off
echo Compiling Java code...
javac *.java
if %errorlevel% neq 0 (
  echo Compilation failed. Please check the code for errors.
  pause
  exit /b
)
echo Compilation successful. Running application...
java Main
pause
