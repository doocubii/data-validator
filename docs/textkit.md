# TextKit - 텍스트 처리 라이브러리

## 개요

TextKit은 텍스트 데이터를 정제하고 분석하는 기능을 제공하는 Python 라이브러리입니다. 자연어 처리의 전처리 단계에서 필요한 다양한 기능들을 쉽게 사용할 수 있도록 설계되었습니다.

## 주요 기능

- **텍스트 정제**: HTML 태그, URL, 이메일, 특수문자 제거
- **단어 추출**: 한국어/영어 텍스트에서 단어 추출
- **빈도 분석**: 단어 빈도 계산 및 불용어 제거
- **감정 분석**: 규칙 기반 간단한 감정 분석
- **텍스트 통계**: 문자 수, 단어 수, 문장 수 등 통계 정보
- **정보 추출**: 이메일, URL, 전화번호 추출

## 설치 및 임포트

```python
from data_validator.textkit import TextProcessor

# 인스턴스 생성
processor = TextProcessor()
```

## 상세 사용법

### 1. 텍스트 정제 (clean_text)

HTML 태그, URL, 이메일 등을 제거하고 깨끗한 텍스트를 생성합니다.

```python
processor = TextProcessor()

# 기본 정제
dirty_text = """
<h1>제목입니다</h1>
이메일: test@example.com
웹사이트: https://example.com
전화: 010-1234-5678
특수문자!@#$%도 포함되어 있습니다.
"""

clean = processor.clean_text(dirty_text)
print(clean)  # "제목입니다 이메일 웹사이트 전화 특수문자 도 포함되어 있습니다"

# 옵션 사용
clean = processor.clean_text(
    dirty_text,
    remove_special_chars=False,  # 특수문자 유지
    remove_numbers=True,         # 숫자 제거
    lowercase=False              # 대소문자 유지
)
```

**매개변수:**
- `text` (str): 정제할 텍스트
- `remove_special_chars` (bool, 기본값: True): 특수문자 제거 여부
- `remove_numbers` (bool, 기본값: False): 숫자 제거 여부
- `lowercase` (bool, 기본값: True): 소문자 변환 여부

### 2. 단어 추출 (extract_words)

텍스트에서 단어를 추출합니다. 한국어와 영어를 자동으로 감지합니다.

```python
# 한국어 텍스트
korean_text = "안녕하세요. 파이썬 프로그래밍을 배우고 있습니다."
words = processor.extract_words(korean_text)
print(words)  # ['안녕하세요', '파이썬', '프로그래밍을', '배우고', '있습니다']

# 영어 텍스트
english_text = "Hello world! Python is amazing."
words = processor.extract_words(english_text)
print(words)  # ['hello', 'world', 'python', 'is', 'amazing']

# 언어 지정
words = processor.extract_words(korean_text, language='ko')  # 한국어로 강제
words = processor.extract_words(english_text, language='en')  # 영어로 강제
```

**매개변수:**
- `text` (str): 입력 텍스트
- `language` (str, 기본값: 'auto'): 언어 설정 ('auto', 'ko', 'en')

### 3. 단어 빈도 분석 (word_frequency)

텍스트에서 가장 빈번하게 나타나는 단어를 찾습니다.

```python
text = """
파이썬은 배우기 쉬운 프로그래밍 언어입니다.
파이썬으로 웹 개발, 데이터 분석, 인공지능 개발이 가능합니다.
파이썬은 다양한 라이브러리를 제공합니다.
"""

# 상위 5개 단어
freq = processor.word_frequency(text, top_n=5)
for word, count in freq.items():
    print(f"{word}: {count}회")

# 불용어 포함
freq = processor.word_frequency(text, top_n=5, remove_stopwords=False)

# 전체 단어 빈도 (top_n=None)
all_freq = processor.word_frequency(text, top_n=None)
```

**매개변수:**
- `text` (str): 입력 텍스트
- `top_n` (int, 기본값: 10): 반환할 상위 단어 개수
- `remove_stopwords` (bool, 기본값: True): 불용어 제거 여부

### 4. 감정 분석 (sentiment_analysis)

텍스트의 감정을 긍정/부정/중립으로 분석합니다.

```python
# 긍정적 텍스트
positive_text = "오늘은 정말 좋은 날이네요! 완벽한 하루입니다."
result = processor.sentiment_analysis(positive_text)
print(result)
# {'positive': 0.25, 'negative': 0.0, 'neutral': 0.75}

# 부정적 텍스트
negative_text = "최악입니다. 정말 실망스럽고 화가 납니다."
result = processor.sentiment_analysis(negative_text)
print(result)
# {'positive': 0.0, 'negative': 0.375, 'neutral': 0.625}

# 감정 판단
if result['positive'] > result['negative']:
    print("긍정적인 텍스트입니다")
elif result['negative'] > result['positive']:
    print("부정적인 텍스트입니다")
else:
    print("중립적인 텍스트입니다")
```

**반환값:**
- `dict`: 감정 점수 딕셔너리
  - `positive` (float): 긍정 비율 (0.0 ~ 1.0)
  - `negative` (float): 부정 비율 (0.0 ~ 1.0)
  - `neutral` (float): 중립 비율 (0.0 ~ 1.0)

### 5. 텍스트 통계 (text_statistics)

텍스트의 다양한 통계 정보를 제공합니다.

```python
text = """
파이썬은 귀도 반 로섬이 개발한 프로그래밍 언어입니다.
1991년에 처음 발표되었으며, 현재 가장 인기 있는 언어 중 하나입니다.
"""

stats = processor.text_statistics(text)
print(stats)
# {
#     'total_chars': 95,              # 전체 문자 수
#     'total_chars_no_space': 78,     # 공백 제외 문자 수
#     'total_words': 13,               # 단어 수
#     'unique_words': 12,              # 고유 단어 수
#     'total_sentences': 2,            # 문장 수
#     'avg_word_length': 5.92,        # 평균 단어 길이
#     'avg_sentence_length': 6.5      # 평균 문장 길이
# }
```

### 6. 정보 추출 기능

#### 이메일 추출 (extract_emails)

```python
text = """
문의사항은 support@example.com으로 보내주세요.
긴급한 경우 admin@company.co.kr로 연락 바랍니다.
"""

emails = processor.extract_emails(text)
print(emails)  # ['support@example.com', 'admin@company.co.kr']
```

#### URL 추출 (extract_urls)

```python
text = """
자세한 정보는 https://www.example.com에서 확인하세요.
문서는 http://docs.example.org/guide에 있습니다.
"""

urls = processor.extract_urls(text)
print(urls)  # ['https://www.example.com', 'http://docs.example.org/guide']
```

#### 전화번호 추출 (extract_phone_numbers)

```python
text = """
고객센터: 02-1234-5678
휴대폰: 010-9876-5432 또는 01098765432
"""

phones = processor.extract_phone_numbers(text)
print(phones)  # ['02-1234-5678', '010-9876-5432', '01098765432']
```

## 실제 사용 예제

### 예제 1: 웹 크롤링 데이터 정제

```python
from data_validator.textkit import TextProcessor

processor = TextProcessor()

# 웹에서 크롤링한 데이터 (HTML 포함)
raw_html = """
<div class="article">
    <h1>파이썬 프로그래밍 가이드</h1>
    <p>작성자: admin@example.com</p>
    <p>파이썬은 <strong>쉽고 강력한</strong> 언어입니다.</p>
    <p>자세한 정보: https://python.org</p>
</div>
"""

# 1. HTML 태그 제거 및 정제
clean_text = processor.clean_text(raw_html)
print("정제된 텍스트:", clean_text)

# 2. 이메일과 URL 추출
emails = processor.extract_emails(raw_html)
urls = processor.extract_urls(raw_html)
print("추출된 이메일:", emails)
print("추출된 URL:", urls)

# 3. 단어 빈도 분석
word_freq = processor.word_frequency(clean_text, top_n=3)
print("주요 키워드:", list(word_freq.keys()))
```

### 예제 2: 리뷰 감정 분석

```python
from data_validator.textkit import TextProcessor

processor = TextProcessor()

reviews = [
    "이 제품 정말 좋아요! 완전 만족합니다.",
    "최악이에요. 돈이 아까워요.",
    "그냥 보통입니다. 특별한 건 없네요.",
    "훌륭한 품질! 다시 구매하고 싶어요."
]

for review in reviews:
    sentiment = processor.sentiment_analysis(review)
    
    # 주요 감정 판단
    if sentiment['positive'] > 0.3:
        label = "긍정적"
    elif sentiment['negative'] > 0.3:
        label = "부정적"
    else:
        label = "중립적"
    
    print(f"리뷰: {review}")
    print(f"감정: {label} (긍정: {sentiment['positive']:.1%}, 부정: {sentiment['negative']:.1%})")
    print()
```

### 예제 3: 문서 요약 정보 생성

```python
from data_validator.textkit import TextProcessor

processor = TextProcessor()

document = """
인공지능(AI)은 인간의 학습능력, 추론능력, 지각능력을 인공적으로 구현한 컴퓨터 시스템입니다.
최근 딥러닝 기술의 발전으로 AI는 이미지 인식, 자연어 처리, 음성 인식 등 다양한 분야에서 
놀라운 성과를 보이고 있습니다. 특히 ChatGPT와 같은 대규모 언어 모델은 인간과 자연스러운 
대화가 가능한 수준까지 발전했습니다.
"""

# 문서 통계
stats = processor.text_statistics(document)
print(f"문서 요약:")
print(f"- 총 {stats['total_words']}개 단어")
print(f"- {stats['unique_words']}개 고유 단어")
print(f"- {stats['total_sentences']}개 문장")
print(f"- 평균 문장 길이: {stats['avg_sentence_length']:.1f} 단어")

# 주요 키워드
keywords = processor.word_frequency(document, top_n=5)
print(f"\n주요 키워드:")
for word, count in keywords.items():
    print(f"  - {word} ({count}회)")

# 텍스트 복잡도 평가
if stats['avg_sentence_length'] > 20:
    print("\n복잡도: 높음 (긴 문장)")
elif stats['avg_sentence_length'] > 10:
    print("\n복잡도: 중간")
else:
    print("\n복잡도: 낮음 (간단한 문장)")
```

## 성능 고려사항

1. **대용량 텍스트 처리**: 매우 큰 텍스트(수 MB 이상)의 경우 청크 단위로 처리하는 것을 권장합니다.
2. **불용어 커스터마이징**: 필요시 `stop_words_ko`와 `stop_words_en` 속성을 수정하여 불용어를 추가/제거할 수 있습니다.
3. **감정 분석 정확도**: 현재 규칙 기반 감정 분석이므로, 더 정확한 분석이 필요한 경우 머신러닝 모델 사용을 고려하세요.

## 확장 가능성

TextProcessor 클래스를 상속하여 기능을 확장할 수 있습니다:

```python
class AdvancedTextProcessor(TextProcessor):
    def __init__(self):
        super().__init__()
        # 추가 불용어
        self.stop_words_ko.update(['그리고', '하지만', '그러나'])
        
    def extract_hashtags(self, text):
        """해시태그 추출"""
        return re.findall(r'#\w+', text)
    
    def extract_mentions(self, text):
        """멘션 추출"""
        return re.findall(r'@\w+', text)
```

## 자주 묻는 질문

**Q: 한국어 형태소 분석이 지원되나요?**
A: 현재는 공백 기반 단순 분리만 지원합니다. 형태소 분석이 필요한 경우 KoNLPy 등의 라이브러리와 함께 사용하세요.

**Q: 다른 언어도 지원되나요?**
A: 현재는 한국어와 영어만 지원합니다. 다른 언어는 기본적인 정제 기능만 작동합니다.

**Q: 감정 분석의 정확도는 어느 정도인가요?**
A: 규칙 기반 분석이므로 단순한 긍정/부정 표현만 감지합니다. 정확한 분석이 필요한 경우 전문 감정 분석 모델을 사용하세요.