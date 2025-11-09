# QR 코드 생성기

URL을 입력하면 QR 코드를 생성하는 GUI 애플리케이션입니다.

## 기능

- URL 입력으로 QR 코드 생성
- 생성된 QR 코드 미리보기
- QR 코드 이미지 파일로 저장
- PyQt5 기반의 사용하기 쉬운 GUI

## 설치 방법

1. 필요한 패키지 설치:
```bash
pip install -r requirements.txt
```

## 실행 방법

### Python으로 직접 실행:
```bash
python qr_generator.py
```

### EXE 파일로 빌드:

Windows에서 `build_exe.bat` 파일을 실행하세요:
```bash
build_exe.bat
```

또는 수동으로:
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "QR코드생성기" qr_generator.py
```

빌드된 EXE 파일은 `dist` 폴더에 생성됩니다.

## 사용 방법

1. 애플리케이션 실행
2. URL 입력 필드에 원하는 URL 입력
3. "QR 코드 생성" 버튼 클릭
4. 생성된 QR 코드 확인
5. 필요시 "이미지로 저장" 버튼으로 PNG 파일로 저장

## 요구사항

- Python 3.7 이상
- PyQt5
- qrcode
- Pillow

