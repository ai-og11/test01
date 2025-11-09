@echo off
echo GitHub 레포지토리 설정 중...
echo.

REM Git 초기화
git init

REM 원격 레포지토리 추가
git remote add origin https://github.com/ai-og11/test01.git

REM 파일 추가
git add .

REM 커밋
git commit -m "Initial commit: QR 코드 생성기 애플리케이션"

echo.
echo 설정 완료!
echo.
echo 다음 명령어로 푸시하세요:
echo   git push -u origin main
echo.
echo 또는 master 브랜치인 경우:
echo   git push -u origin master
echo.
pause

