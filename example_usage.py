#!/usr/bin/env python3
"""
데이터 검증 라이브러리 사용 예제
"""

import sys
sys.path.insert(0, 'src')

from data_validator.textkit import TextProcessor
from data_validator.validator import DataValidator
from data_validator.fileutils import FileManager
from data_validator.datekit import DateCalculator
from datetime import datetime, date


def example_textkit():
    """TextKit 사용 예제"""
    print("\n" + "="*50)
    print("TextKit 사용 예제")
    print("="*50)
    
    processor = TextProcessor()
    
    # 텍스트 정제
    dirty_text = """
    안녕하세요! 오늘은 2024년 1월 15일입니다.
    이메일: test@example.com
    웹사이트: https://www.example.com
    전화번호: 010-1234-5678
    <p>HTML 태그도 제거됩니다</p>
    """
    
    clean_text = processor.clean_text(dirty_text)
    print(f"\n원본 텍스트:\n{dirty_text}")
    print(f"\n정제된 텍스트:\n{clean_text}")
    
    # 단어 빈도 분석
    sample_text = """
    파이썬은 배우기 쉽고 강력한 프로그래밍 언어입니다.
    파이썬을 사용하면 다양한 작업을 효율적으로 처리할 수 있습니다.
    데이터 분석, 웹 개발, 인공지능 등 파이썬의 활용 분야는 매우 넓습니다.
    """
    
    word_freq = processor.word_frequency(sample_text, top_n=5)
    print(f"\n단어 빈도 (상위 5개):")
    for word, count in word_freq.items():
        print(f"  {word}: {count}회")
    
    # 감정 분석
    positive_text = "오늘은 정말 좋은 날이네요! 완벽하고 훌륭한 결과입니다."
    negative_text = "최악의 상황입니다. 정말 실망스럽고 화가 나네요."
    
    pos_sentiment = processor.sentiment_analysis(positive_text)
    neg_sentiment = processor.sentiment_analysis(negative_text)
    
    print(f"\n긍정적 텍스트 감정 분석: {pos_sentiment}")
    print(f"부정적 텍스트 감정 분석: {neg_sentiment}")
    
    # 텍스트 통계
    stats = processor.text_statistics(sample_text)
    print(f"\n텍스트 통계:")
    for key, value in stats.items():
        print(f"  {key}: {value}")


def example_validator():
    """Validator 사용 예제"""
    print("\n" + "="*50)
    print("Validator 사용 예제")
    print("="*50)
    
    validator = DataValidator()
    
    # 이메일 검증
    emails = [
        "valid@example.com",
        "invalid.email",
        "test@sub.domain.com"
    ]
    
    print("\n이메일 검증:")
    for email in emails:
        is_valid = validator.validate_email(email)
        print(f"  {email}: {'✓ 유효' if is_valid else '✗ 무효'}")
    
    # 전화번호 검증
    phones = [
        "010-1234-5678",
        "02-123-4567",
        "123456",
        "01012345678"
    ]
    
    print("\n전화번호 검증:")
    for phone in phones:
        is_valid = validator.validate_phone(phone, country='KR')
        print(f"  {phone}: {'✓ 유효' if is_valid else '✗ 무효'}")
    
    # URL 검증
    urls = [
        "https://www.example.com",
        "http://sub.domain.co.kr/path",
        "not-a-url",
        "ftp://files.example.com"
    ]
    
    print("\nURL 검증:")
    for url in urls:
        is_valid = validator.validate_url(url)
        print(f"  {url}: {'✓ 유효' if is_valid else '✗ 무효'}")
    
    # 비밀번호 강도 검증
    passwords = [
        "weak",
        "Medium123",
        "Strong@Pass123"
    ]
    
    print("\n비밀번호 강도 검증:")
    for password in passwords:
        result = validator.validate_password(password)
        print(f"  {password}:")
        print(f"    유효성: {'✓' if result['valid'] else '✗'}")
        print(f"    강도: {result['strength']} (점수: {result['score']}/6)")
        if result['errors']:
            print(f"    문제: {', '.join(result['errors'])}")
    
    # 일괄 검증
    user_data = {
        'email': 'user@example.com',
        'phone': '010-9876-5432',
        'website': 'https://mysite.com'
    }
    
    rules = {
        'email': 'email',
        'phone': 'phone',
        'website': 'url'
    }
    
    print("\n일괄 데이터 검증:")
    results = validator.batch_validate(user_data, rules)
    for field, result in results.items():
        status = '✓' if result['valid'] else '✗'
        print(f"  {field}: {result['value']} [{status}]")


def example_fileutils():
    """FileUtils 사용 예제"""
    print("\n" + "="*50)
    print("FileUtils 사용 예제")
    print("="*50)
    
    manager = FileManager()
    
    # 테스트 파일 생성
    import tempfile
    import os
    
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
        test_file = f.name
        f.write("테스트 파일 내용입니다.\n여러 줄의 텍스트가 포함되어 있습니다.")
    
    print(f"\n테스트 파일 생성: {test_file}")
    
    # 파일 정보 조회
    file_info = manager.get_file_info(test_file)
    if file_info:
        print("\n파일 정보:")
        print(f"  이름: {file_info['name']}")
        print(f"  크기: {file_info['size_readable']}")
        print(f"  수정일: {file_info['modified']}")
        print(f"  MD5: {file_info['md5']}")
    
    # 백업 생성
    backup_path = manager.create_backup(test_file)
    if backup_path:
        print(f"\n백업 생성 완료: {backup_path}")
    
    # 체크섬 계산
    checksum = manager.calculate_checksum(test_file, 'sha256')
    print(f"\nSHA256 체크섬: {checksum}")
    
    # 파일 검색 (현재 디렉토리)
    print("\n현재 디렉토리의 Python 파일:")
    py_files = manager.find_files('.', '*.py', recursive=False)
    for file in py_files[:5]:  # 처음 5개만 표시
        print(f"  - {file}")
    
    # 테스트 파일 정리
    os.unlink(test_file)
    if backup_path and os.path.exists(backup_path):
        os.unlink(backup_path)
    print("\n테스트 파일 정리 완료")


def example_datekit():
    """DateKit 사용 예제"""
    print("\n" + "="*50)
    print("DateKit 사용 예제")
    print("="*50)
    
    calculator = DateCalculator()
    
    # 날짜 차이 계산
    start = "2024-01-01"
    end = "2024-12-31"
    days = calculator.calculate_days_between(start, end)
    print(f"\n{start}부터 {end}까지: {days}일")
    
    # 근무일 계산
    business_days = calculator.calculate_business_days(start, end)
    print(f"근무일수: {business_days}일")
    
    # 근무일 추가
    base_date = "2024-01-15"
    new_date = calculator.add_business_days(base_date, 10)
    print(f"\n{base_date}에서 근무일 10일 후: {new_date}")
    
    # 시간대 변환
    dt = "2024-01-15 15:30:00"
    seoul_time = calculator.convert_timezone(dt, from_tz='Asia/Seoul', to_tz='UTC')
    print(f"\n서울 시간 {dt} -> UTC: {seoul_time}")
    
    # 주차 정보
    week_info = calculator.get_week_info("2024-01-15")
    print(f"\n2024-01-15의 주차 정보:")
    print(f"  {week_info['year']}년 {week_info['week_number']}주차")
    print(f"  {week_info['weekday_name']}")
    print(f"  주 시작: {week_info['week_start']}")
    print(f"  주 종료: {week_info['week_end']}")
    
    # 월 정보
    month_info = calculator.get_month_info(2024, 1)
    print(f"\n2024년 1월 정보:")
    print(f"  총 일수: {month_info['total_days']}일")
    print(f"  근무일: {month_info['business_days']}일")
    print(f"  주 수: {month_info['weeks_in_month']}주")
    
    # 분기 정보
    quarter_info = calculator.get_quarter_info("2024-04-15")
    print(f"\n2024-04-15의 분기 정보:")
    print(f"  {quarter_info['year']}년 {quarter_info['quarter']}분기")
    print(f"  시작: {quarter_info['quarter_start']}")
    print(f"  종료: {quarter_info['quarter_end']}")
    print(f"  총 일수: {quarter_info['total_days']}일")
    print(f"  근무일: {quarter_info['business_days']}일")
    
    # 나이 계산
    age_info = calculator.calculate_age("1990-05-15", "2024-01-15")
    print(f"\n나이 정보 (1990-05-15 생):")
    print(f"  만 나이: {age_info['international_age']}세")
    print(f"  한국 나이: {age_info['korean_age']}세")
    print(f"  다음 생일: {age_info['next_birthday']}")
    print(f"  생일까지 남은 일: {age_info['days_to_birthday']}일")
    
    # 시간 형식 변환
    duration = calculator.format_duration(93784)
    print(f"\n93784초 = {duration}")
    
    seconds = calculator.parse_duration("2d 5h 30m")
    print(f"2d 5h 30m = {seconds}초")
    
    # 기간별 날짜 범위
    print("\n기간별 날짜 범위:")
    periods = ['today', 'this_week', 'this_month', 'this_year']
    for period in periods:
        start, end = calculator.get_date_range(period, "2024-01-15")
        print(f"  {period}: {start} ~ {end}")


def main():
    """메인 실행 함수"""
    print("\n" + "="*60)
    print(" 파이썬 라이브러리 샘플 사용 예제")
    print("="*60)
    
    examples = {
        '1': ('TextKit - 텍스트 처리', example_textkit),
        '2': ('Validator - 데이터 검증', example_validator),
        '3': ('FileUtils - 파일 관리', example_fileutils),
        '4': ('DateKit - 날짜/시간 계산', example_datekit),
        '5': ('전체 실행', None)
    }
    
    print("\n실행할 예제를 선택하세요:")
    for key, (name, _) in examples.items():
        print(f"  {key}. {name}")
    print("  0. 종료")
    
    while True:
        choice = input("\n선택 (0-5): ").strip()
        
        if choice == '0':
            print("프로그램을 종료합니다.")
            break
        elif choice == '5':
            # 전체 실행
            for key in ['1', '2', '3', '4']:
                examples[key][1]()
            print("\n모든 예제 실행 완료!")
        elif choice in examples:
            examples[choice][1]()
        else:
            print("잘못된 선택입니다. 다시 선택해주세요.")


if __name__ == "__main__":
    main()