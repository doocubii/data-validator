# Data Validator 라이브러리 문서

Python을 위한 종합적인 데이터 처리 및 검증 라이브러리 모음입니다.

## 🚀 소개

Data Validator는 4개의 강력한 라이브러리로 구성된 Python 패키지입니다:

- **TextKit**: 텍스트 처리 및 분석
- **Validator**: 데이터 형식 검증
- **FileUtils**: 파일 및 디렉토리 관리
- **DateKit**: 날짜/시간 계산 및 처리

각 라이브러리는 독립적으로 사용 가능하며, 실무에서 자주 사용되는 기능들을 제공합니다.

## 📚 문서 목록

### 시작하기
- [설치 가이드](installation.md) - 라이브러리 설치 방법
- [빠른 시작](usage.md) - 기본 사용법과 예제

### 라이브러리별 문서
- [TextKit 문서](textkit.md) - 텍스트 처리 라이브러리 상세 가이드
- [Validator 문서](validator.md) - 데이터 검증 라이브러리 상세 가이드
- [FileUtils 문서](fileutils.md) - 파일 관리 유틸리티 상세 가이드
- [DateKit 문서](datekit.md) - 날짜/시간 계산 라이브러리 상세 가이드

### 참조 문서
- [API Reference](api_reference.md) - 전체 API 레퍼런스
- [예제 코드](../example_usage.py) - 실행 가능한 예제 스크립트

## 🎯 주요 기능

### TextKit
- 텍스트 정제 (HTML, URL, 특수문자 제거)
- 단어 추출 및 빈도 분석
- 간단한 감정 분석
- 이메일, URL, 전화번호 추출
- 텍스트 통계 정보

### Validator
- 이메일, 전화번호, URL 검증
- 신용카드, 주민등록번호 검증
- 비밀번호 강도 평가
- JSON 검증
- 일괄 검증 기능

### FileUtils
- 파일 복사, 이동, 삭제
- 자동 백업 생성
- 파일 압축/해제 (ZIP, TAR)
- 디렉토리 동기화
- 체크섬 계산

### DateKit
- 날짜 차이 계산
- 근무일 계산 (공휴일 제외)
- 시간대 변환
- 주/월/분기 정보 조회
- 나이 계산

## 💻 빠른 예제

```python
# TextKit 예제
from data_validator.textkit import TextProcessor

processor = TextProcessor()
clean_text = processor.clean_text("<p>Hello World!</p>")
word_freq = processor.word_frequency("파이썬은 훌륭한 언어입니다.")

# Validator 예제
from data_validator.validator import DataValidator

validator = DataValidator()
is_valid = validator.validate_email("user@example.com")
password_strength = validator.validate_password("SecurePass123!")

# FileUtils 예제
from data_validator.fileutils import FileManager

manager = FileManager()
backup_path = manager.create_backup("/important/file.txt")
manager.compress_files(["file1.txt", "file2.txt"], "archive.zip")

# DateKit 예제
from data_validator.datekit import DateCalculator

calculator = DateCalculator()
business_days = calculator.calculate_business_days("2024-01-01", "2024-01-31")
age_info = calculator.calculate_age("1990-05-15")
```

## 🔧 요구사항

- Python 3.7 이상
- 표준 라이브러리만 사용 (외부 의존성 없음)

## 📄 라이선스

MIT License

## 🤝 기여하기

버그 리포트, 기능 제안, 풀 리퀘스트를 환영합니다!

## 📞 지원

문제가 있거나 질문이 있으시면 GitHub Issues를 통해 문의해주세요.
