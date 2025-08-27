
cd .\Vw3000
set dd=%date:~8,2%
set mm=%date:~5,2%
set yy=%date:~0,4%
set backup_date=%date:~0,4%%date:~5,2%%date:~8,2%_%time:~0,2%%time:~3,2%%time:~6,2%
copy .\db\sql3iccard.db .\db\sql3iccard_%backup_date%.db 
del  .\db\sql3iccard.db
copy .\static\wgcomm\sql3iccard20231215.db .\db\sql3iccard.db
cd ..

