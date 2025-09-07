# Project Structure

이 프로젝트는 다음과 같은 폴더 구조를 따릅니다:

```
src/data_validator/
├── __init__.py
├── __main__.py
├── cli.py
├── data_validator.py
├── utils.py
├── textkit.py        # 텍스트 처리 라이브러리
├── validator.py      # 데이터 검증 라이브러리
├── fileutils.py      # 파일 관리 유틸리티
└── datekit.py        # 날짜/시간 계산기
```

## 작업 규칙
- 모든 새로운 모듈은 `src/data_validator/` 폴더 내에 생성합니다
- 기존 파일 구조를 유지하면서 새로운 기능을 추가합니다
- 각 모듈은 독립적으로 작동할 수 있도록 설계합니다