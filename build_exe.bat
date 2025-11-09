@echo off
echo QR 코드 생성기 EXE 파일 빌드 중...
echo.

REM 가상환경 생성 (없는 경우)
if not exist venv (
    echo 가상환경 생성 중...
    python -m venv venv
)

REM 가상환경 활성화
call venv\Scripts\activate.bat

REM 필요한 패키지 설치
echo 패키지 설치 중...
pip install -r requirements.txt
pip install pyinstaller

REM EXE 파일 생성
echo EXE 파일 생성 중...
pyinstaller --onefile --windowed --name "QR코드생성기" --icon=NONE qr_generator.py

echo.
echo 빌드 완료! dist 폴더에 EXE 파일이 생성되었습니다.
pause

