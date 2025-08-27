@echo off
REM !!!!   !!!!!!!!!!!
@echo off
%1 mshta vbscript:CreateObject("Shell.Application").ShellExecute("cmd.exe","/c %~s0 ::","","runas",1)(window.close)&&exit
@echo off
cd /d %~dp0
@echo off
set SERVICE_NAME=wg1001
sc query | findstr /I %SERVICE_NAME% >nul
if errorlevel 1 (
   REM echo %SERVICE_NAME% not running
) else (
   REM echo %SERVICE_NAME% running
.\nssm.exe stop %SERVICE_NAME%  confirm
.\nssm.exe remove %SERVICE_NAME% confirm
@echo/
)

set SERVICE_NAME=wgVw3000
sc query | findstr /I %SERVICE_NAME% >nul
if errorlevel 1 (
   REM echo %SERVICE_NAME% not running
) else (
   REM echo %SERVICE_NAME% running
.\nssm.exe stop %SERVICE_NAME%  confirm
.\nssm.exe remove %SERVICE_NAME% confirm
@echo/
)

set SERVICE_NAME=Vw3000
sc query | findstr /I %SERVICE_NAME% >nul
if errorlevel 1 (
   REM echo %SERVICE_NAME% not running
) else (
   REM echo %SERVICE_NAME% running
.\nssm.exe stop %SERVICE_NAME%  confirm
.\nssm.exe remove %SERVICE_NAME% confirm
@echo/
)

@echo/
.\nssm.exe install wg1001 %CD%\..\Python3\wg1001.exe  %CD%\..\Vw3000\1001CloudServer.py
.\nssm.exe install wgVw3000 %CD%\..\Python3\wgVw3000.exe  %CD%\..\Vw3000\Vw3000.py

@echo/
.\nssm.exe start wg1001 
.\nssm.exe start wgVw3000 

@echo/
@echo !!!visit web:  http://localhost:61085/      (user: abc   password: 123)
start /B explorer.exe "http://localhost:61085"
@echo/
@echo/

pause