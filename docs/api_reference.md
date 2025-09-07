# API Reference - 전체 API 레퍼런스

이 문서는 data_validator 패키지의 모든 클래스와 메서드에 대한 상세한 API 레퍼런스를 제공합니다.

## 목차

1. [TextKit API](#textkit-api)
2. [Validator API](#validator-api)
3. [FileUtils API](#fileutils-api)
4. [DateKit API](#datekit-api)

---

## TextKit API

### Class: `TextProcessor`

텍스트 처리를 위한 메인 클래스입니다.

#### `__init__(self)`

TextProcessor 인스턴스를 초기화합니다.

**속성:**
- `stop_words_ko` (set): 한국어 불용어 세트
- `stop_words_en` (set): 영어 불용어 세트

#### `clean_text(text, remove_special_chars=True, remove_numbers=False, lowercase=True)`

텍스트를 정제합니다.

**Parameters:**
- `text` (str): 정제할 텍스트
- `remove_special_chars` (bool): 특수문자 제거 여부 (기본값: True)
- `remove_numbers` (bool): 숫자 제거 여부 (기본값: False)
- `lowercase` (bool): 소문자 변환 여부 (기본값: True)

**Returns:**
- `str`: 정제된 텍스트

**Example:**
```python
processor = TextProcessor()
clean = processor.clean_text("<p>Hello World!</p>", remove_special_chars=True)
```

#### `extract_words(text, language='auto')`

텍스트에서 단어를 추출합니다.

**Parameters:**
- `text` (str): 입력 텍스트
- `language` (str): 언어 설정 ('auto', 'ko', 'en') (기본값: 'auto')

**Returns:**
- `List[str]`: 추출된 단어 리스트

#### `word_frequency(text, top_n=10, remove_stopwords=True)`

단어 빈도를 계산합니다.

**Parameters:**
- `text` (str): 입력 텍스트
- `top_n` (int): 반환할 상위 단어 개수 (기본값: 10)
- `remove_stopwords` (bool): 불용어 제거 여부 (기본값: True)

**Returns:**
- `Dict[str, int]`: 단어별 빈도 딕셔너리

#### `sentiment_analysis(text)`

텍스트의 감정을 분석합니다.

**Parameters:**
- `text` (str): 분석할 텍스트

**Returns:**
- `Dict[str, float]`: 감정 점수 딕셔너리
  - `positive` (float): 긍정 비율
  - `negative` (float): 부정 비율
  - `neutral` (float): 중립 비율

#### `text_statistics(text)`

텍스트 통계 정보를 제공합니다.

**Parameters:**
- `text` (str): 입력 텍스트

**Returns:**
- `Dict[str, int]`: 통계 정보 딕셔너리
  - `total_chars`: 전체 문자 수
  - `total_chars_no_space`: 공백 제외 문자 수
  - `total_words`: 단어 수
  - `unique_words`: 고유 단어 수
  - `total_sentences`: 문장 수
  - `avg_word_length`: 평균 단어 길이
  - `avg_sentence_length`: 평균 문장 길이

#### `extract_emails(text)`

텍스트에서 이메일 주소를 추출합니다.

**Parameters:**
- `text` (str): 입력 텍스트

**Returns:**
- `List[str]`: 이메일 주소 리스트

#### `extract_urls(text)`

텍스트에서 URL을 추출합니다.

**Parameters:**
- `text` (str): 입력 텍스트

**Returns:**
- `List[str]`: URL 리스트

#### `extract_phone_numbers(text)`

텍스트에서 전화번호를 추출합니다 (한국 형식).

**Parameters:**
- `text` (str): 입력 텍스트

**Returns:**
- `List[str]`: 전화번호 리스트

---

## Validator API

### Class: `DataValidator`

데이터 검증을 위한 메인 클래스입니다.

#### `__init__(self)`

DataValidator 인스턴스를 초기화합니다.

**속성:**
- `error_messages` (dict): 검증 실패 시 에러 메시지

#### `validate_email(email)`

이메일 주소의 유효성을 검증합니다.

**Parameters:**
- `email` (str): 검증할 이메일 주소

**Returns:**
- `bool`: 유효성 여부

#### `validate_phone(phone, country='KR')`

전화번호의 유효성을 검증합니다.

**Parameters:**
- `phone` (str): 검증할 전화번호
- `country` (str): 국가 코드 ('KR', 'US') (기본값: 'KR')

**Returns:**
- `bool`: 유효성 여부

#### `validate_url(url, require_protocol=True)`

URL의 유효성을 검증합니다.

**Parameters:**
- `url` (str): 검증할 URL
- `require_protocol` (bool): 프로토콜 필수 여부 (기본값: True)

**Returns:**
- `bool`: 유효성 여부

#### `validate_ip(ip, version=4)`

IP 주소의 유효성을 검증합니다.

**Parameters:**
- `ip` (str): 검증할 IP 주소
- `version` (int): IP 버전 (4 또는 6) (기본값: 4)

**Returns:**
- `bool`: 유효성 여부

#### `validate_credit_card(card_number)`

신용카드 번호의 유효성을 검증합니다 (Luhn 알고리즘).

**Parameters:**
- `card_number` (str): 검증할 카드 번호

**Returns:**
- `bool`: 유효성 여부

#### `validate_korean_id(id_number)`

한국 주민등록번호의 유효성을 검증합니다.

**Parameters:**
- `id_number` (str): 주민등록번호

**Returns:**
- `bool`: 유효성 여부

#### `validate_business_number(business_number)`

한국 사업자등록번호의 유효성을 검증합니다.

**Parameters:**
- `business_number` (str): 사업자등록번호

**Returns:**
- `bool`: 유효성 여부

#### `validate_postal_code(postal_code, country='KR')`

우편번호의 유효성을 검증합니다.

**Parameters:**
- `postal_code` (str): 우편번호
- `country` (str): 국가 코드 (기본값: 'KR')

**Returns:**
- `bool`: 유효성 여부

#### `validate_password(password, min_length=8, require_uppercase=True, require_lowercase=True, require_digit=True, require_special=True)`

비밀번호 강도를 검증합니다.

**Parameters:**
- `password` (str): 검증할 비밀번호
- `min_length` (int): 최소 길이 (기본값: 8)
- `require_uppercase` (bool): 대문자 필수 여부 (기본값: True)
- `require_lowercase` (bool): 소문자 필수 여부 (기본값: True)
- `require_digit` (bool): 숫자 필수 여부 (기본값: True)
- `require_special` (bool): 특수문자 필수 여부 (기본값: True)

**Returns:**
- `Dict[str, Any]`: 검증 결과
  - `valid` (bool): 유효성 여부
  - `errors` (list): 오류 메시지 리스트
  - `strength` (str): 비밀번호 강도
  - `score` (int): 강도 점수 (0-6)

#### `validate_json(json_str)`

JSON 문자열의 유효성을 검증합니다.

**Parameters:**
- `json_str` (str): JSON 문자열

**Returns:**
- `Dict[str, Any]`: 검증 결과
  - `valid` (bool): 유효성 여부
  - `data` (Any): 파싱된 데이터
  - `error` (str): 오류 메시지

#### `validate_date(date_str, format='%Y-%m-%d')`

날짜 형식의 유효성을 검증합니다.

**Parameters:**
- `date_str` (str): 날짜 문자열
- `format` (str): 날짜 형식 (기본값: '%Y-%m-%d')

**Returns:**
- `bool`: 유효성 여부

#### `batch_validate(data, rules)`

여러 데이터를 한번에 검증합니다.

**Parameters:**
- `data` (Dict[str, str]): 검증할 데이터 딕셔너리
- `rules` (Dict[str, str]): 각 필드에 대한 검증 규칙

**Returns:**
- `Dict[str, Dict[str, Any]]`: 각 필드별 검증 결과

---

## FileUtils API

### Class: `FileManager`

파일 관리를 위한 메인 클래스입니다.

#### `__init__(self, log_file=None)`

FileManager 인스턴스를 초기화합니다.

**Parameters:**
- `log_file` (str, optional): 로그 파일 경로

#### `copy_file(source, destination, overwrite=False)`

파일을 복사합니다.

**Parameters:**
- `source` (str): 원본 파일 경로
- `destination` (str): 대상 경로
- `overwrite` (bool): 덮어쓰기 여부 (기본값: False)

**Returns:**
- `bool`: 성공 여부

#### `move_file(source, destination, overwrite=False)`

파일을 이동합니다.

**Parameters:**
- `source` (str): 원본 파일 경로
- `destination` (str): 대상 경로
- `overwrite` (bool): 덮어쓰기 여부 (기본값: False)

**Returns:**
- `bool`: 성공 여부

#### `delete_file(file_path, secure=False)`

파일을 삭제합니다.

**Parameters:**
- `file_path` (str): 삭제할 파일 경로
- `secure` (bool): 안전 삭제 여부 (기본값: False)

**Returns:**
- `bool`: 성공 여부

#### `create_backup(source, backup_dir=None, timestamp=True)`

파일/디렉토리의 백업을 생성합니다.

**Parameters:**
- `source` (str): 백업할 파일/디렉토리
- `backup_dir` (str, optional): 백업 저장 디렉토리
- `timestamp` (bool): 타임스탬프 추가 여부 (기본값: True)

**Returns:**
- `Optional[str]`: 백업 파일 경로 또는 None

#### `compress_files(files, output, format='zip', compression_level=6)`

파일을 압축합니다.

**Parameters:**
- `files` (List[str]): 압축할 파일 목록
- `output` (str): 출력 파일 경로
- `format` (str): 압축 형식 ('zip', 'tar', 'tar.gz') (기본값: 'zip')
- `compression_level` (int): 압축 레벨 (0-9) (기본값: 6)

**Returns:**
- `bool`: 성공 여부

#### `extract_archive(archive, destination=None)`

압축 파일을 해제합니다.

**Parameters:**
- `archive` (str): 압축 파일 경로
- `destination` (str, optional): 해제할 디렉토리

**Returns:**
- `bool`: 성공 여부

#### `get_file_info(file_path)`

파일 정보를 조회합니다.

**Parameters:**
- `file_path` (str): 파일 경로

**Returns:**
- `Optional[Dict[str, Any]]`: 파일 정보 딕셔너리
  - `name`: 파일명
  - `path`: 절대 경로
  - `size`: 크기 (바이트)
  - `size_readable`: 읽기 쉬운 크기
  - `is_file`: 파일 여부
  - `is_dir`: 디렉토리 여부
  - `created`: 생성일
  - `modified`: 수정일
  - `accessed`: 접근일
  - `extension`: 확장자 (파일인 경우)
  - `md5`: MD5 체크섬 (파일인 경우)

#### `calculate_checksum(file_path, algorithm='md5')`

파일의 체크섬을 계산합니다.

**Parameters:**
- `file_path` (str): 파일 경로
- `algorithm` (str): 해시 알고리즘 ('md5', 'sha1', 'sha256') (기본값: 'md5')

**Returns:**
- `Optional[str]`: 체크섬 문자열

#### `find_files(directory, pattern='*', recursive=True)`

파일을 검색합니다.

**Parameters:**
- `directory` (str): 검색할 디렉토리
- `pattern` (str): 파일 패턴 (glob 패턴) (기본값: '*')
- `recursive` (bool): 하위 디렉토리 검색 여부 (기본값: True)

**Returns:**
- `List[str]`: 파일 경로 리스트

#### `sync_directories(source, destination, delete_extra=False)`

디렉토리를 동기화합니다.

**Parameters:**
- `source` (str): 원본 디렉토리
- `destination` (str): 대상 디렉토리
- `delete_extra` (bool): 대상에만 있는 파일 삭제 여부 (기본값: False)

**Returns:**
- `bool`: 성공 여부

---

## DateKit API

### Class: `DateCalculator`

날짜/시간 계산을 위한 메인 클래스입니다.

#### `__init__(self, default_timezone='Asia/Seoul')`

DateCalculator 인스턴스를 초기화합니다.

**Parameters:**
- `default_timezone` (str): 기본 시간대 (기본값: 'Asia/Seoul')

**속성:**
- `default_timezone` (str): 기본 시간대
- `korean_holidays` (dict): 한국 공휴일 딕셔너리

#### `calculate_days_between(start_date, end_date, date_format='%Y-%m-%d')`

두 날짜 사이의 일수를 계산합니다.

**Parameters:**
- `start_date` (Union[str, date, datetime]): 시작 날짜
- `end_date` (Union[str, date, datetime]): 종료 날짜
- `date_format` (str): 날짜 형식 (문자열인 경우) (기본값: '%Y-%m-%d')

**Returns:**
- `int`: 일수 차이

#### `calculate_business_days(start_date, end_date, exclude_holidays=True, custom_holidays=None)`

근무일을 계산합니다.

**Parameters:**
- `start_date` (Union[str, date, datetime]): 시작 날짜
- `end_date` (Union[str, date, datetime]): 종료 날짜
- `exclude_holidays` (bool): 공휴일 제외 여부 (기본값: True)
- `custom_holidays` (List[str], optional): 추가 휴일 리스트

**Returns:**
- `int`: 근무일 수

#### `add_business_days(start_date, days, exclude_holidays=True)`

근무일 기준으로 날짜를 더합니다.

**Parameters:**
- `start_date` (Union[str, date, datetime]): 시작 날짜
- `days` (int): 추가할 근무일 수
- `exclude_holidays` (bool): 공휴일 제외 여부 (기본값: True)

**Returns:**
- `date`: 계산된 날짜

#### `convert_timezone(dt, from_tz=None, to_tz='UTC', dt_format='%Y-%m-%d %H:%M:%S')`

시간대를 변환합니다.

**Parameters:**
- `dt` (Union[str, datetime]): 변환할 날짜/시간
- `from_tz` (str, optional): 원본 시간대
- `to_tz` (str): 대상 시간대 (기본값: 'UTC')
- `dt_format` (str): 날짜/시간 형식 (문자열인 경우)

**Returns:**
- `datetime`: 변환된 datetime 객체

#### `get_week_info(target_date=None)`

주차 정보를 조회합니다.

**Parameters:**
- `target_date` (Union[str, date, datetime], optional): 대상 날짜

**Returns:**
- `dict`: 주차 정보
  - `year`: 연도
  - `week_number`: 주차 번호
  - `weekday`: 요일 번호 (0=월요일)
  - `weekday_name`: 요일 이름
  - `week_start`: 주 시작일
  - `week_end`: 주 종료일
  - `is_weekend`: 주말 여부

#### `get_month_info(year=None, month=None)`

월 정보를 조회합니다.

**Parameters:**
- `year` (int, optional): 연도
- `month` (int, optional): 월

**Returns:**
- `dict`: 월 정보
  - `year`: 연도
  - `month`: 월
  - `month_name`: 월 이름
  - `first_day`: 첫날
  - `last_day`: 마지막날
  - `total_days`: 총 일수
  - `business_days`: 근무일 수
  - `first_weekday`: 첫날 요일
  - `weeks_in_month`: 주 수

#### `get_quarter_info(target_date=None)`

분기 정보를 조회합니다.

**Parameters:**
- `target_date` (Union[str, date, datetime], optional): 대상 날짜

**Returns:**
- `dict`: 분기 정보
  - `year`: 연도
  - `quarter`: 분기
  - `quarter_start`: 분기 시작일
  - `quarter_end`: 분기 종료일
  - `months`: 포함된 월 리스트
  - `total_days`: 총 일수
  - `business_days`: 근무일 수

#### `calculate_age(birth_date, reference_date=None)`

나이를 계산합니다.

**Parameters:**
- `birth_date` (Union[str, date, datetime]): 생년월일
- `reference_date` (Union[str, date, datetime], optional): 기준 날짜

**Returns:**
- `dict`: 나이 정보
  - `international_age`: 만 나이
  - `korean_age`: 한국 나이
  - `birth_date`: 생년월일
  - `next_birthday`: 다음 생일
  - `days_to_birthday`: 생일까지 남은 일수
  - `total_days_lived`: 살아온 총 일수

#### `format_duration(seconds)`

초를 읽기 쉬운 형식으로 변환합니다.

**Parameters:**
- `seconds` (int): 초 단위 시간

**Returns:**
- `str`: 형식화된 문자열

#### `parse_duration(duration_str)`

시간 문자열을 초로 변환합니다.

**Parameters:**
- `duration_str` (str): 시간 문자열 (예: "2d 3h 30m")

**Returns:**
- `int`: 초 단위 시간

#### `get_date_range(period, reference_date=None)`

기간별 날짜 범위를 조회합니다.

**Parameters:**
- `period` (str): 기간 ('today', 'yesterday', 'this_week', 'last_week', 'this_month', 'last_month', 'this_year', 'last_year')
- `reference_date` (Union[str, date, datetime], optional): 기준 날짜

**Returns:**
- `Tuple[date, date]`: (시작일, 종료일) 튜플

---

## 타입 힌트

모든 메서드는 Python 3.5+ 타입 힌트를 지원합니다:

```python
from typing import List, Dict, Optional, Union, Any, Tuple
from datetime import datetime, date, time
```

## 예외 처리

대부분의 메서드는 예외를 발생시키지 않고 다음과 같이 처리합니다:

- 검증 메서드: `False` 반환
- 파일 작업 메서드: `False` 또는 `None` 반환
- 정보 조회 메서드: `None` 또는 빈 딕셔너리 반환

에러는 로그에 기록됩니다 (FileManager의 경우).

## 성능 특성

### 시간 복잡도

- 텍스트 처리: O(n) - n은 텍스트 길이
- 파일 검색: O(n*m) - n은 파일 수, m은 패턴 매칭
- 날짜 계산: O(d) - d는 날짜 범위

### 공간 복잡도

- 대부분의 작업: O(1) 또는 O(n)
- 파일 압축: O(n) - n은 파일 크기

## 스레드 안전성

- TextProcessor: 스레드 안전 (상태 변경 없음)
- DataValidator: 스레드 안전 (상태 변경 없음)
- FileManager: 파일 작업은 OS 레벨에서 처리
- DateCalculator: 스레드 안전 (상태 변경 없음)

## 버전 호환성

- Python 3.7+ 필요
- Python 3.9+ 권장 (zoneinfo 내장)

## 라이선스

이 라이브러리는 MIT 라이선스 하에 배포됩니다.