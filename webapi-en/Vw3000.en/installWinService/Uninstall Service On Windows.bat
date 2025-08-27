@echo off
%1 mshta vbscript:CreateObject("Shell.Application").ShellExecute("cmd.exe","/c %~s0 ::","","runas",1)(window.close)&&exit
@echo off
cd /d %~dp0
@echo off
set SERVICE_NAME=wg1001
sc query | findstr /I %SERVICE_NAME% >nul
if errorlevel 1 (
   echo %SERVICE_NAME% not running.
) else (
   REM echo %SERVICE_NAME% running.
.\nssm.exe stop %SERVICE_NAME%  confirm
.\nssm.exe remove %SERVICE_NAME% confirm
@echo/
)

set SERVICE_NAME=wgVw3000 
sc query | findstr /I %SERVICE_NAME% >nul
if errorlevel 1 (
   echo %SERVICE_NAME% not running.
) else (
   REM echo %SERVICE_NAME% running
.\nssm.exe stop %SERVICE_NAME%  confirm
.\nssm.exe remove %SERVICE_NAME% confirm
@echo/
)

set SERVICE_NAME=Vw3000 
sc query | findstr /I %SERVICE_NAME% >nul
if errorlevel 1 (
   REM echo %SERVICE_NAME% not running.
) else (
   REM echo %SERVICE_NAME% running
.\nssm.exe stop %SERVICE_NAME%  confirm
.\nssm.exe remove %SERVICE_NAME% confirm
@echo/
)

@echo/
pause