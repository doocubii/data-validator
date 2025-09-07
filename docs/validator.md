# Validator - 데이터 검증 라이브러리

## 개요

Validator는 다양한 형식의 데이터를 검증하는 Python 라이브러리입니다. 이메일, 전화번호, URL 등 일반적인 데이터 형식부터 신용카드, 주민등록번호 등 특수한 형식까지 폭넓게 지원합니다.

## 주요 기능

- **이메일 검증**: RFC 표준에 따른 이메일 주소 검증
- **전화번호 검증**: 국가별 전화번호 형식 검증 (한국, 미국 지원)
- **URL 검증**: HTTP/HTTPS URL 형식 검증
- **IP 주소 검증**: IPv4, IPv6 주소 검증
- **신용카드 검증**: Luhn 알고리즘을 사용한 카드번호 검증
- **한국 특화 검증**: 주민등록번호, 사업자등록번호, 우편번호
- **비밀번호 강도 검증**: 복잡도 및 보안 수준 평가
- **JSON 검증**: JSON 문자열 유효성 검사
- **날짜 형식 검증**: 다양한 날짜 형식 검증
- **일괄 검증**: 여러 필드를 한번에 검증

## 설치 및 임포트

```python
from data_validator.validator import DataValidator

# 인스턴스 생성
validator = DataValidator()
```

## 상세 사용법

### 1. 이메일 검증 (validate_email)

RFC 5322 표준에 따라 이메일 주소의 유효성을 검사합니다.

```python
validator = DataValidator()

# 유효한 이메일
print(validator.validate_email("user@example.com"))        # True
print(validator.validate_email("test.user@domain.co.kr"))  # True
print(validator.validate_email("admin+tag@company.com"))   # True

# 유효하지 않은 이메일
print(validator.validate_email("invalid.email"))           # False
print(validator.validate_email("@example.com"))            # False
print(validator.validate_email("user@"))                   # False

# 실제 사용 예제
email = input("이메일을 입력하세요: ")
if validator.validate_email(email):
    print("유효한 이메일 주소입니다.")
else:
    print("올바른 이메일 형식이 아닙니다.")
```

### 2. 전화번호 검증 (validate_phone)

국가별 전화번호 형식을 검증합니다.

```python
# 한국 전화번호 검증
korean_phones = [
    "010-1234-5678",    # 유효: 휴대폰
    "02-123-4567",      # 유효: 서울 지역번호
    "031-8000-1234",    # 유효: 경기 지역번호
    "070-1234-5678",    # 유효: 인터넷전화
    "01012345678",      # 유효: 하이픈 없음
    "123-456",          # 무효: 잘못된 형식
]

for phone in korean_phones:
    valid = validator.validate_phone(phone, country='KR')
    print(f"{phone}: {'✓' if valid else '✗'}")

# 미국 전화번호 검증
us_phones = [
    "212-555-1234",     # 유효: 뉴욕 지역번호
    "2125551234",       # 유효: 하이픈 없음
    "123-456-7890",     # 무효: 잘못된 지역번호
]

for phone in us_phones:
    valid = validator.validate_phone(phone, country='US')
    print(f"{phone}: {'✓' if valid else '✗'}")
```

**매개변수:**
- `phone` (str): 검증할 전화번호
- `country` (str, 기본값: 'KR'): 국가 코드 ('KR', 'US')

### 3. URL 검증 (validate_url)

웹 URL의 유효성을 검사합니다.

```python
# 기본 검증 (프로토콜 필수)
urls = [
    "https://www.example.com",           # 유효
    "http://subdomain.example.co.kr",    # 유효
    "https://example.com/path?query=1",  # 유효
    "www.example.com",                   # 무효: 프로토콜 없음
    "ftp://files.example.com",           # 무효: HTTP/HTTPS가 아님
]

for url in urls:
    valid = validator.validate_url(url)
    print(f"{url}: {'✓' if valid else '✗'}")

# 프로토콜 선택적 검증
urls_without_protocol = [
    "www.example.com",      # 유효
    "example.com",          # 유효
    "sub.example.co.kr",    # 유효
]

for url in urls_without_protocol:
    valid = validator.validate_url(url, require_protocol=False)
    print(f"{url}: {'✓' if valid else '✗'}")
```

**매개변수:**
- `url` (str): 검증할 URL
- `require_protocol` (bool, 기본값: True): 프로토콜(http/https) 필수 여부

### 4. IP 주소 검증 (validate_ip)

IPv4 및 IPv6 주소를 검증합니다.

```python
# IPv4 검증
ipv4_addresses = [
    "192.168.1.1",      # 유효
    "10.0.0.1",         # 유효
    "255.255.255.255",  # 유효
    "256.1.1.1",        # 무효: 256은 범위 초과
    "192.168.1",        # 무효: 불완전한 주소
]

for ip in ipv4_addresses:
    valid = validator.validate_ip(ip, version=4)
    print(f"IPv4 {ip}: {'✓' if valid else '✗'}")

# IPv6 검증
ipv6_addresses = [
    "2001:0db8:85a3:0000:0000:8a2e:0370:7334",  # 유효
    "::1",                                        # 유효: 루프백
    "invalid::ipv6::address",                    # 무효
]

for ip in ipv6_addresses:
    valid = validator.validate_ip(ip, version=6)
    print(f"IPv6 {ip}: {'✓' if valid else '✗'}")
```

### 5. 신용카드 번호 검증 (validate_credit_card)

Luhn 알고리즘을 사용하여 신용카드 번호의 유효성을 검사합니다.

```python
# 테스트용 카드 번호
test_cards = [
    "4532015112830366",     # 유효: Visa 테스트 번호
    "5425233430109903",     # 유효: Mastercard 테스트 번호
    "4532-0151-1283-0366",  # 유효: 하이픈 포함
    "1234567890123456",     # 무효: Luhn 체크 실패
]

for card in test_cards:
    valid = validator.validate_credit_card(card)
    # 카드 번호 마스킹 (보안을 위해)
    masked = card[:4] + "*" * (len(card) - 8) + card[-4:] if len(card) > 8 else card
    print(f"{masked}: {'✓ 유효한 카드' if valid else '✗ 유효하지 않은 카드'}")

# 실제 사용 예제 (결제 폼)
def process_payment(card_number):
    if not validator.validate_credit_card(card_number):
        return {"success": False, "error": "유효하지 않은 카드 번호입니다."}
    
    # 카드 종류 판별
    if card_number.startswith('4'):
        card_type = "Visa"
    elif card_number.startswith(('51', '52', '53', '54', '55')):
        card_type = "Mastercard"
    else:
        card_type = "기타"
    
    return {"success": True, "card_type": card_type}
```

### 6. 한국 주민등록번호 검증 (validate_korean_id)

한국 주민등록번호의 체크섬을 검증합니다.

```python
# 주민등록번호 검증 (테스트용 예제)
ids = [
    "123456-1234567",  # 형식은 맞지만 체크섬이 틀림
    "1234561234567",   # 하이픈 없는 형식
]

for id_num in ids:
    valid = validator.validate_korean_id(id_num)
    # 개인정보 보호를 위해 마스킹
    if '-' in id_num:
        masked = id_num[:8] + "******"
    else:
        masked = id_num[:6] + "-" + id_num[6:7] + "******"
    print(f"{masked}: {'✓' if valid else '✗'}")

# 실제 사용 예제
def verify_identity(id_number):
    """본인 인증 함수"""
    if not validator.validate_korean_id(id_number):
        return {"verified": False, "message": "올바른 주민등록번호 형식이 아닙니다."}
    
    # 생년월일 추출
    year = id_number[:2]
    month = id_number[2:4]
    day = id_number[4:6]
    
    return {
        "verified": True,
        "birth_date": f"{year}-{month}-{day}"
    }
```

### 7. 사업자등록번호 검증 (validate_business_number)

한국 사업자등록번호의 유효성을 검사합니다.

```python
# 사업자등록번호 검증
business_numbers = [
    "123-45-67890",     # 형식은 맞지만 체크섬이 틀림
    "1234567890",       # 하이픈 없는 형식
    "220-81-62517",     # 유효한 형식 (예제)
]

for biz_num in business_numbers:
    valid = validator.validate_business_number(biz_num)
    print(f"사업자번호 {biz_num}: {'✓ 유효' if valid else '✗ 무효'}")

# 실제 사용 예제
def register_business(company_info):
    """사업자 등록 함수"""
    biz_num = company_info.get('business_number', '')
    
    if not validator.validate_business_number(biz_num):
        return {
            "success": False,
            "error": "유효하지 않은 사업자등록번호입니다."
        }
    
    return {
        "success": True,
        "message": "사업자 등록이 완료되었습니다."
    }
```

### 8. 비밀번호 강도 검증 (validate_password)

비밀번호의 복잡도와 보안 수준을 평가합니다.

```python
# 기본 검증
passwords = [
    "weak",
    "Medium123",
    "Strong@Pass123",
    "VeryStr0ng!P@ssw0rd#2024"
]

for password in passwords:
    result = validator.validate_password(password)
    print(f"\n비밀번호: {'*' * len(password)}")
    print(f"  유효성: {'✓' if result['valid'] else '✗'}")
    print(f"  강도: {result['strength']} (점수: {result['score']}/6)")
    if result['errors']:
        print(f"  개선 필요: {', '.join(result['errors'])}")

# 커스텀 규칙 적용
custom_result = validator.validate_password(
    "MyPassword",
    min_length=10,           # 최소 10자
    require_uppercase=True,   # 대문자 필수
    require_lowercase=True,   # 소문자 필수
    require_digit=True,      # 숫자 필수
    require_special=False    # 특수문자 선택
)

# 실제 사용 예제: 회원가입 폼
def register_user(username, password):
    """사용자 등록 함수"""
    # 비밀번호 검증
    pwd_result = validator.validate_password(password)
    
    if not pwd_result['valid']:
        return {
            "success": False,
            "errors": pwd_result['errors']
        }
    
    if pwd_result['strength'] in ['very_weak', 'weak']:
        return {
            "success": False,
            "errors": ["더 강력한 비밀번호를 사용해주세요."]
        }
    
    # 등록 진행
    return {
        "success": True,
        "message": f"사용자 {username} 등록 완료",
        "password_strength": pwd_result['strength']
    }
```

**반환값:**
- `valid` (bool): 모든 요구사항 충족 여부
- `errors` (list): 충족하지 못한 요구사항 목록
- `strength` (str): 비밀번호 강도 ('very_weak', 'weak', 'medium', 'strong', 'very_strong')
- `score` (int): 강도 점수 (0-6)

### 9. JSON 검증 (validate_json)

JSON 문자열의 유효성을 검사하고 파싱합니다.

```python
# JSON 문자열 검증
json_strings = [
    '{"name": "John", "age": 30}',           # 유효
    '{"items": [1, 2, 3], "count": 3}',      # 유효
    '{"invalid": "json"',                    # 무효: 중괄호 닫기 누락
    'not a json string',                     # 무효: JSON 형식이 아님
]

for json_str in json_strings:
    result = validator.validate_json(json_str)
    if result['valid']:
        print(f"✓ 유효한 JSON")
        print(f"  파싱된 데이터: {result['data']}")
    else:
        print(f"✗ 유효하지 않은 JSON")
        print(f"  오류: {result['error']}")

# API 응답 검증 예제
def process_api_response(response_text):
    """API 응답 처리"""
    json_result = validator.validate_json(response_text)
    
    if not json_result['valid']:
        return {
            "error": "Invalid API response",
            "details": json_result['error']
        }
    
    data = json_result['data']
    return {
        "success": True,
        "data": data
    }
```

### 10. 날짜 형식 검증 (validate_date)

다양한 형식의 날짜 문자열을 검증합니다.

```python
# 기본 형식 (YYYY-MM-DD)
dates = [
    "2024-01-15",   # 유효
    "2024-13-01",   # 무효: 13월은 없음
    "2024-02-30",   # 무효: 2월 30일은 없음
]

for date_str in dates:
    valid = validator.validate_date(date_str)
    print(f"{date_str}: {'✓' if valid else '✗'}")

# 다른 형식 지정
date_formats = [
    ("15/01/2024", "%d/%m/%Y"),      # 일/월/년
    ("01-15-2024", "%m-%d-%Y"),      # 월-일-년
    ("2024.01.15", "%Y.%m.%d"),      # 년.월.일
    ("15 Jan 2024", "%d %b %Y"),     # 일 월(영문) 년
]

for date_str, format_str in date_formats:
    valid = validator.validate_date(date_str, format=format_str)
    print(f"{date_str} (형식: {format_str}): {'✓' if valid else '✗'}")
```

### 11. 일괄 검증 (batch_validate)

여러 필드를 한번에 검증합니다.

```python
# 사용자 입력 데이터
user_data = {
    'email': 'john.doe@example.com',
    'phone': '010-1234-5678',
    'website': 'https://johndoe.com',
    'ip_address': '192.168.1.100',
    'card_number': '4532015112830366'
}

# 검증 규칙 정의
validation_rules = {
    'email': 'email',
    'phone': 'phone',
    'website': 'url',
    'ip_address': 'ip',
    'card_number': 'credit_card'
}

# 일괄 검증 실행
results = validator.batch_validate(user_data, validation_rules)

# 결과 출력
print("검증 결과:")
for field, result in results.items():
    status = '✓' if result['valid'] else '✗'
    print(f"  {field}: {status}")
    if not result['valid']:
        print(f"    오류: {result['error']}")

# 전체 유효성 확인
all_valid = all(r['valid'] for r in results.values())
if all_valid:
    print("\n모든 데이터가 유효합니다!")
else:
    print("\n일부 데이터가 유효하지 않습니다.")

# 실제 사용 예제: 회원가입 폼 검증
def validate_registration_form(form_data):
    """회원가입 폼 전체 검증"""
    rules = {
        'email': 'email',
        'phone': 'phone',
        'business_number': 'business_number'  # 선택 필드
    }
    
    results = validator.batch_validate(form_data, rules)
    
    # 오류 수집
    errors = {}
    for field, result in results.items():
        if not result['valid']:
            errors[field] = result['error']
    
    if errors:
        return {
            "valid": False,
            "errors": errors
        }
    
    return {
        "valid": True,
        "message": "모든 입력이 유효합니다."
    }
```

## 실제 사용 예제

### 예제 1: 회원가입 폼 검증

```python
from data_validator.validator import DataValidator

class UserRegistration:
    def __init__(self):
        self.validator = DataValidator()
    
    def register(self, form_data):
        """완전한 회원가입 검증"""
        errors = []
        
        # 이메일 검증
        if not self.validator.validate_email(form_data.get('email', '')):
            errors.append("올바른 이메일 주소를 입력해주세요.")
        
        # 비밀번호 검증
        pwd_result = self.validator.validate_password(
            form_data.get('password', ''),
            min_length=8
        )
        if not pwd_result['valid']:
            errors.extend(pwd_result['errors'])
        elif pwd_result['strength'] == 'very_weak':
            errors.append("비밀번호가 너무 약합니다.")
        
        # 전화번호 검증 (선택)
        phone = form_data.get('phone', '')
        if phone and not self.validator.validate_phone(phone):
            errors.append("올바른 전화번호 형식이 아닙니다.")
        
        # 약관 동의 확인
        if not form_data.get('agree_terms'):
            errors.append("이용약관에 동의해주세요.")
        
        if errors:
            return {
                "success": False,
                "errors": errors
            }
        
        # 실제 등록 처리
        return {
            "success": True,
            "user_id": self.create_user(form_data),
            "message": "회원가입이 완료되었습니다."
        }
    
    def create_user(self, data):
        # 실제 사용자 생성 로직
        return "user_12345"

# 사용 예
registration = UserRegistration()
result = registration.register({
    'email': 'newuser@example.com',
    'password': 'SecurePass123!',
    'phone': '010-9876-5432',
    'agree_terms': True
})
print(result)
```

### 예제 2: API 입력 검증 미들웨어

```python
from data_validator.validator import DataValidator

class ValidationMiddleware:
    def __init__(self):
        self.validator = DataValidator()
    
    def validate_request(self, endpoint, data):
        """API 엔드포인트별 검증"""
        
        # 엔드포인트별 검증 규칙
        validation_schemas = {
            '/api/user/create': {
                'email': 'email',
                'phone': 'phone'
            },
            '/api/payment/process': {
                'card_number': 'credit_card',
                'email': 'email'
            },
            '/api/business/register': {
                'business_number': 'business_number',
                'email': 'email',
                'website': 'url'
            }
        }
        
        schema = validation_schemas.get(endpoint)
        if not schema:
            return {"valid": True}  # 검증 규칙이 없으면 통과
        
        # 필수 필드 체크
        missing_fields = [field for field in schema if field not in data]
        if missing_fields:
            return {
                "valid": False,
                "errors": f"필수 필드 누락: {', '.join(missing_fields)}"
            }
        
        # 데이터 검증
        results = self.validator.batch_validate(data, schema)
        invalid_fields = {
            field: result['error'] 
            for field, result in results.items() 
            if not result['valid']
        }
        
        if invalid_fields:
            return {
                "valid": False,
                "errors": invalid_fields
            }
        
        return {"valid": True}

# 사용 예
middleware = ValidationMiddleware()

# 사용자 생성 API
user_data = {
    'email': 'user@example.com',
    'phone': '010-1234-5678'
}
result = middleware.validate_request('/api/user/create', user_data)
if result['valid']:
    print("✓ 요청 데이터가 유효합니다")
else:
    print(f"✗ 검증 실패: {result['errors']}")
```

### 예제 3: 데이터 임포트 검증

```python
from data_validator.validator import DataValidator
import csv

class DataImporter:
    def __init__(self):
        self.validator = DataValidator()
    
    def import_customers(self, csv_file):
        """고객 데이터 CSV 임포트"""
        valid_records = []
        invalid_records = []
        
        with open(csv_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row_num, row in enumerate(reader, start=2):  # 헤더 제외
                # 각 레코드 검증
                errors = []
                
                # 이메일 검증
                if not self.validator.validate_email(row.get('email', '')):
                    errors.append('이메일')
                
                # 전화번호 검증
                if not self.validator.validate_phone(row.get('phone', '')):
                    errors.append('전화번호')
                
                # 웹사이트 검증 (선택)
                website = row.get('website', '')
                if website and not self.validator.validate_url(website, require_protocol=False):
                    errors.append('웹사이트')
                
                if errors:
                    invalid_records.append({
                        'row': row_num,
                        'data': row,
                        'errors': f"잘못된 필드: {', '.join(errors)}"
                    })
                else:
                    valid_records.append(row)
        
        # 결과 반환
        return {
            'total': len(valid_records) + len(invalid_records),
            'valid': len(valid_records),
            'invalid': len(invalid_records),
            'valid_records': valid_records,
            'invalid_records': invalid_records
        }
    
    def generate_import_report(self, result):
        """임포트 결과 보고서 생성"""
        print(f"\n=== 데이터 임포트 결과 ===")
        print(f"전체 레코드: {result['total']}")
        print(f"유효한 레코드: {result['valid']} ✓")
        print(f"무효한 레코드: {result['invalid']} ✗")
        
        if result['invalid_records']:
            print(f"\n오류 상세:")
            for record in result['invalid_records'][:5]:  # 처음 5개만 표시
                print(f"  행 {record['row']}: {record['errors']}")
                print(f"    데이터: {record['data']['email']}")
        
        success_rate = (result['valid'] / result['total']) * 100
        print(f"\n성공률: {success_rate:.1f}%")
        
        return success_rate >= 95  # 95% 이상 성공시 True

# 사용 예
importer = DataImporter()
# result = importer.import_customers('customers.csv')
# if importer.generate_import_report(result):
#     print("\n✓ 임포트 성공!")
# else:
#     print("\n✗ 임포트 실패 - 데이터를 확인해주세요.")
```

## 커스터마이징

### 에러 메시지 커스터마이징

```python
class CustomValidator(DataValidator):
    def __init__(self):
        super().__init__()
        # 에러 메시지 커스터마이징
        self.error_messages = {
            'email': '이메일 주소가 올바르지 않습니다. 예: user@example.com',
            'phone': '전화번호 형식이 올바르지 않습니다. 예: 010-1234-5678',
            'url': 'URL 형식이 올바르지 않습니다. http:// 또는 https://로 시작해야 합니다.',
            'ip': 'IP 주소 형식이 올바르지 않습니다.',
            'credit_card': '신용카드 번호가 올바르지 않습니다. 숫자만 입력해주세요.',
            'korean_id': '주민등록번호 형식이 올바르지 않습니다.',
            'business_number': '사업자등록번호가 올바르지 않습니다. 예: 123-45-67890',
            'postal_code': '우편번호 형식이 올바르지 않습니다.'
        }
```

### 추가 검증 메서드 구현

```python
class ExtendedValidator(DataValidator):
    def validate_korean_phone_carrier(self, phone):
        """통신사별 전화번호 검증"""
        phone = re.sub(r'\D', '', phone)
        
        carriers = {
            'SKT': ['010', '011', '016', '017', '018', '019'],
            'KT': ['010', '016', '018', '019'],
            'LGU+': ['010', '016', '018', '019'],
            'MVNO': ['050', '070']
        }
        
        prefix = phone[:3] if len(phone) >= 3 else ''
        
        for carrier, prefixes in carriers.items():
            if prefix in prefixes:
                return {"valid": True, "carrier": carrier}
        
        return {"valid": False, "carrier": None}
    
    def validate_bank_account(self, bank_code, account_number):
        """은행 계좌번호 검증"""
        bank_formats = {
            '004': r'^\d{12,14}$',  # KB국민은행
            '088': r'^\d{10,14}$',  # 신한은행
            '020': r'^\d{11,13}$',  # 우리은행
            '081': r'^\d{12,14}$',  # 하나은행
        }
        
        pattern = bank_formats.get(bank_code)
        if not pattern:
            return False
        
        account_number = re.sub(r'\D', '', account_number)
        return bool(re.match(pattern, account_number))
```

## 성능 고려사항

1. **정규식 캐싱**: 자주 사용되는 정규식은 미리 컴파일하여 성능을 향상시킬 수 있습니다.
2. **일괄 검증 활용**: 여러 필드를 검증할 때는 `batch_validate`를 사용하는 것이 효율적입니다.
3. **조기 종료**: 검증 실패시 즉시 False를 반환하여 불필요한 연산을 줄입니다.

## 보안 고려사항

1. **민감 정보 로깅 금지**: 주민등록번호, 신용카드 번호 등은 로그에 남기지 않도록 주의하세요.
2. **마스킹 처리**: 민감한 정보를 표시할 때는 일부만 보이도록 마스킹 처리하세요.
3. **검증 != 인증**: 형식 검증은 데이터의 유효성만 확인합니다. 실제 존재 여부는 별도 확인이 필요합니다.

## 자주 묻는 질문

**Q: 국제 전화번호도 검증 가능한가요?**
A: 현재는 한국과 미국만 지원합니다. 다른 국가는 클래스를 확장하여 추가할 수 있습니다.

**Q: 실제 이메일 주소의 존재 여부도 확인할 수 있나요?**
A: 이 라이브러리는 형식만 검증합니다. 실제 존재 여부는 이메일 인증 등의 추가 절차가 필요합니다.

**Q: 신용카드의 유효기간이나 CVV도 검증 가능한가요?**
A: 현재는 카드 번호의 Luhn 체크만 지원합니다. 유효기간과 CVV는 별도 구현이 필요합니다.