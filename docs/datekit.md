# DateKit - 날짜/시간 계산 라이브러리

## 개요

DateKit은 날짜와 시간 관련 계산을 쉽게 수행할 수 있도록 도와주는 Python 라이브러리입니다. 근무일 계산, 시간대 변환, 날짜 범위 조회 등 실무에서 자주 사용되는 날짜/시간 관련 기능을 제공합니다.

## 주요 기능

- **날짜 계산**: 날짜 간 차이, 날짜 더하기/빼기
- **근무일 계산**: 주말과 공휴일을 제외한 근무일 계산
- **시간대 변환**: 다양한 시간대 간 변환
- **주/월/분기 정보**: 주차, 월, 분기별 상세 정보
- **나이 계산**: 만 나이, 한국 나이 계산
- **기간 조회**: 이번 주, 지난 달 등 기간별 날짜 범위
- **시간 형식 변환**: 초를 읽기 쉬운 형식으로 변환
- **한국 공휴일 지원**: 한국 법정 공휴일 자동 인식

## 설치 및 임포트

```python
from data_validator.datekit import DateCalculator

# 기본 인스턴스 생성 (기본 시간대: Asia/Seoul)
calculator = DateCalculator()

# 다른 시간대로 생성
calculator = DateCalculator(default_timezone='America/New_York')
```

## 상세 사용법

### 1. 날짜 차이 계산 (calculate_days_between)

두 날짜 사이의 일수를 계산합니다.

```python
calculator = DateCalculator()

# 문자열 날짜 사용
days = calculator.calculate_days_between('2024-01-01', '2024-12-31')
print(f"일수 차이: {days}일")  # 365일

# datetime 객체 사용
from datetime import datetime, date
start = date(2024, 1, 1)
end = date(2024, 3, 1)
days = calculator.calculate_days_between(start, end)
print(f"일수 차이: {days}일")  # 60일

# 다른 날짜 형식 사용
days = calculator.calculate_days_between(
    '01/01/2024', 
    '31/12/2024',
    date_format='%d/%m/%Y'
)

# 실제 사용 예제: 프로젝트 기간 계산
def calculate_project_duration(start_date, end_date):
    calculator = DateCalculator()
    
    total_days = calculator.calculate_days_between(start_date, end_date)
    weeks = total_days // 7
    remaining_days = total_days % 7
    
    return {
        'total_days': total_days,
        'weeks': weeks,
        'remaining_days': remaining_days,
        'months': total_days / 30  # 대략적인 개월 수
    }

result = calculate_project_duration('2024-01-15', '2024-06-30')
print(f"프로젝트 기간: {result['weeks']}주 {result['remaining_days']}일")
```

### 2. 근무일 계산 (calculate_business_days)

주말과 공휴일을 제외한 실제 근무일을 계산합니다.

```python
# 기본 근무일 계산 (주말만 제외)
business_days = calculator.calculate_business_days(
    '2024-01-01',
    '2024-01-31',
    exclude_holidays=False
)
print(f"1월 근무일: {business_days}일")

# 공휴일 포함 계산
business_days = calculator.calculate_business_days(
    '2024-01-01',
    '2024-01-31',
    exclude_holidays=True  # 한국 공휴일 자동 제외
)
print(f"1월 실제 근무일: {business_days}일")

# 커스텀 휴일 추가
custom_holidays = [
    '2024-01-15',  # 회사 창립기념일
    '2024-01-20',  # 특별 휴무
]

business_days = calculator.calculate_business_days(
    '2024-01-01',
    '2024-01-31',
    exclude_holidays=True,
    custom_holidays=custom_holidays
)

# 실제 사용 예제: 프로젝트 일정 계산
class ProjectScheduler:
    def __init__(self):
        self.calculator = DateCalculator()
    
    def estimate_completion(self, start_date, required_days):
        """필요한 근무일 기준으로 완료일 예측"""
        current_date = datetime.strptime(start_date, '%Y-%m-%d').date()
        days_counted = 0
        
        while days_counted < required_days:
            current_date = self.calculator.add_business_days(
                current_date, 1
            )
            days_counted += 1
        
        return current_date
    
    def calculate_sprint_days(self, sprint_start, sprint_end):
        """스프린트 기간의 실제 근무일"""
        return self.calculator.calculate_business_days(
            sprint_start,
            sprint_end,
            exclude_holidays=True
        )

scheduler = ProjectScheduler()
completion = scheduler.estimate_completion('2024-01-15', 20)
print(f"예상 완료일: {completion}")
```

### 3. 근무일 더하기 (add_business_days)

특정 날짜에서 근무일 기준으로 날짜를 더하거나 뺍니다.

```python
# 근무일 10일 후
future_date = calculator.add_business_days('2024-01-15', 10)
print(f"10 근무일 후: {future_date}")

# 근무일 5일 전 (음수 사용)
past_date = calculator.add_business_days('2024-01-15', -5)
print(f"5 근무일 전: {past_date}")

# 공휴일 제외
future_date = calculator.add_business_days(
    '2024-12-20', 
    5, 
    exclude_holidays=True
)
print(f"연말 5 근무일 후: {future_date}")

# 실제 사용 예제: 결재 처리 기한
def calculate_approval_deadline(submission_date, processing_days=3):
    calculator = DateCalculator()
    
    deadline = calculator.add_business_days(
        submission_date,
        processing_days,
        exclude_holidays=True
    )
    
    # 주말인 경우 다음 근무일로 조정
    while deadline.weekday() >= 5:  # 토요일(5) 또는 일요일(6)
        deadline = calculator.add_business_days(deadline, 1)
    
    return {
        'submission': submission_date,
        'deadline': deadline,
        'processing_days': processing_days
    }

result = calculate_approval_deadline('2024-01-25', 3)
print(f"제출일: {result['submission']}, 처리 기한: {result['deadline']}")
```

### 4. 시간대 변환 (convert_timezone)

다양한 시간대 간 날짜/시간을 변환합니다.

```python
# 서울 시간을 UTC로 변환
seoul_time = '2024-01-15 15:30:00'
utc_time = calculator.convert_timezone(
    seoul_time,
    from_tz='Asia/Seoul',
    to_tz='UTC'
)
print(f"서울 {seoul_time} -> UTC {utc_time}")

# 뉴욕 시간으로 변환
ny_time = calculator.convert_timezone(
    seoul_time,
    from_tz='Asia/Seoul',
    to_tz='America/New_York'
)
print(f"서울 {seoul_time} -> 뉴욕 {ny_time}")

# datetime 객체 사용
from datetime import datetime
now = datetime.now()
utc_now = calculator.convert_timezone(now, to_tz='UTC')
print(f"현재 UTC: {utc_now}")

# 실제 사용 예제: 글로벌 회의 스케줄러
class GlobalMeetingScheduler:
    def __init__(self):
        self.calculator = DateCalculator()
        self.offices = {
            'Seoul': 'Asia/Seoul',
            'Tokyo': 'Asia/Tokyo',
            'London': 'Europe/London',
            'New York': 'America/New_York',
            'Los Angeles': 'America/Los_Angeles'
        }
    
    def schedule_meeting(self, meeting_time, host_city='Seoul'):
        """각 오피스별 회의 시간 계산"""
        host_tz = self.offices[host_city]
        schedule = {}
        
        for city, tz in self.offices.items():
            local_time = self.calculator.convert_timezone(
                meeting_time,
                from_tz=host_tz,
                to_tz=tz
            )
            schedule[city] = local_time.strftime('%Y-%m-%d %H:%M')
        
        return schedule
    
    def find_best_meeting_time(self, date):
        """모든 오피스가 근무 시간인 최적 회의 시간 찾기"""
        best_times = []
        
        # 서울 기준 9시부터 18시까지 체크
        for hour in range(9, 18):
            meeting_time = f"{date} {hour:02d}:00:00"
            schedule = self.schedule_meeting(meeting_time)
            
            # 각 오피스의 근무 시간 체크
            all_working = True
            for city, local_time in schedule.items():
                hour_local = int(local_time.split()[1].split(':')[0])
                if hour_local < 8 or hour_local >= 19:
                    all_working = False
                    break
            
            if all_working:
                best_times.append({
                    'seoul_time': meeting_time,
                    'schedule': schedule
                })
        
        return best_times

scheduler = GlobalMeetingScheduler()
schedule = scheduler.schedule_meeting('2024-01-15 14:00:00', 'Seoul')
for city, time in schedule.items():
    print(f"{city}: {time}")
```

### 5. 주차 정보 (get_week_info)

특정 날짜의 주차 정보를 조회합니다.

```python
# 오늘의 주차 정보
week_info = calculator.get_week_info()
print(f"현재: {week_info['year']}년 {week_info['week_number']}주차")
print(f"요일: {week_info['weekday_name']}")
print(f"주말 여부: {week_info['is_weekend']}")

# 특정 날짜의 주차 정보
week_info = calculator.get_week_info('2024-01-15')
print(f"2024-01-15: {week_info['year']}년 {week_info['week_number']}주차")
print(f"주 시작: {week_info['week_start']}")
print(f"주 종료: {week_info['week_end']}")

# 실제 사용 예제: 주간 보고서 생성
def generate_weekly_report(date):
    calculator = DateCalculator()
    week_info = calculator.get_week_info(date)
    
    # 해당 주의 근무일 계산
    business_days = calculator.calculate_business_days(
        week_info['week_start'],
        week_info['week_end']
    )
    
    report = {
        'title': f"{week_info['year']}년 {week_info['week_number']}주차 보고서",
        'period': f"{week_info['week_start']} ~ {week_info['week_end']}",
        'business_days': business_days,
        'weekend_days': 7 - business_days
    }
    
    return report

report = generate_weekly_report('2024-01-15')
print(f"보고서: {report['title']}")
print(f"기간: {report['period']}")
print(f"근무일: {report['business_days']}일")
```

### 6. 월 정보 (get_month_info)

특정 월의 상세 정보를 조회합니다.

```python
# 현재 월 정보
month_info = calculator.get_month_info()
print(f"이번 달: {month_info['month_name']}")
print(f"총 일수: {month_info['total_days']}일")
print(f"근무일: {month_info['business_days']}일")

# 특정 월 정보
month_info = calculator.get_month_info(2024, 2)  # 2024년 2월
print(f"2024년 2월:")
print(f"  첫날: {month_info['first_day']}")
print(f"  마지막날: {month_info['last_day']}")
print(f"  총 일수: {month_info['total_days']}일")
print(f"  근무일: {month_info['business_days']}일")
print(f"  주 수: {month_info['weeks_in_month']}주")

# 실제 사용 예제: 월간 급여 계산
class PayrollCalculator:
    def __init__(self):
        self.calculator = DateCalculator()
    
    def calculate_monthly_pay(self, year, month, daily_rate):
        """월 근무일 기준 급여 계산"""
        month_info = self.calculator.get_month_info(year, month)
        
        # 근무일 기준 급여
        base_pay = month_info['business_days'] * daily_rate
        
        # 주말 근무 수당 (가정)
        weekend_days = month_info['total_days'] - month_info['business_days']
        weekend_pay = weekend_days * daily_rate * 0.5  # 50% 추가
        
        return {
            'year': year,
            'month': month,
            'business_days': month_info['business_days'],
            'base_pay': base_pay,
            'weekend_allowance': weekend_pay,
            'total_pay': base_pay + weekend_pay
        }
    
    def calculate_hourly_rate(self, monthly_salary, year, month):
        """월급을 시급으로 환산"""
        month_info = self.calculator.get_month_info(year, month)
        total_hours = month_info['business_days'] * 8  # 일 8시간 기준
        
        return {
            'monthly_salary': monthly_salary,
            'working_hours': total_hours,
            'hourly_rate': monthly_salary / total_hours
        }

payroll = PayrollCalculator()
pay = payroll.calculate_monthly_pay(2024, 1, 200000)
print(f"1월 급여: {pay['total_pay']:,}원")
```

### 7. 분기 정보 (get_quarter_info)

분기별 정보를 조회합니다.

```python
# 현재 분기 정보
quarter_info = calculator.get_quarter_info()
print(f"현재: {quarter_info['year']}년 {quarter_info['quarter']}분기")

# 특정 날짜의 분기 정보
quarter_info = calculator.get_quarter_info('2024-04-15')
print(f"2024년 {quarter_info['quarter']}분기")
print(f"시작: {quarter_info['quarter_start']}")
print(f"종료: {quarter_info['quarter_end']}")
print(f"포함 월: {quarter_info['months']}")
print(f"총 일수: {quarter_info['total_days']}일")
print(f"근무일: {quarter_info['business_days']}일")

# 실제 사용 예제: 분기별 실적 관리
class QuarterlyPerformance:
    def __init__(self):
        self.calculator = DateCalculator()
    
    def get_quarter_targets(self, year):
        """연간 목표를 분기별로 배분"""
        quarters = []
        
        for q in range(1, 5):
            # 각 분기의 첫날 기준으로 정보 조회
            month = (q - 1) * 3 + 1
            date = f"{year}-{month:02d}-01"
            info = self.calculator.get_quarter_info(date)
            
            # 근무일 비율로 목표 배분
            quarters.append({
                'quarter': q,
                'period': f"{info['quarter_start']} ~ {info['quarter_end']}",
                'business_days': info['business_days'],
                'weight': info['business_days'] / 250  # 연간 약 250 근무일 기준
            })
        
        return quarters
    
    def days_remaining_in_quarter(self, date=None):
        """분기 내 남은 일수 계산"""
        if date is None:
            date = datetime.now().date()
        
        quarter_info = self.calculator.get_quarter_info(date)
        remaining_days = self.calculator.calculate_days_between(
            date,
            quarter_info['quarter_end']
        )
        
        remaining_business_days = self.calculator.calculate_business_days(
            date,
            quarter_info['quarter_end']
        )
        
        return {
            'total_remaining': remaining_days,
            'business_remaining': remaining_business_days,
            'quarter_end': quarter_info['quarter_end']
        }

performance = QuarterlyPerformance()
targets = performance.get_quarter_targets(2024)
for target in targets:
    print(f"Q{target['quarter']}: 가중치 {target['weight']:.1%}")
```

### 8. 나이 계산 (calculate_age)

생년월일을 기준으로 나이를 계산합니다.

```python
# 현재 나이 계산
age_info = calculator.calculate_age('1990-05-15')
print(f"만 나이: {age_info['international_age']}세")
print(f"한국 나이: {age_info['korean_age']}세")
print(f"다음 생일: {age_info['next_birthday']}")
print(f"생일까지: {age_info['days_to_birthday']}일")

# 특정 날짜 기준 나이
age_info = calculator.calculate_age(
    birth_date='1990-05-15',
    reference_date='2025-01-01'
)
print(f"2025년 1월 1일 기준 만 나이: {age_info['international_age']}세")

# 실제 사용 예제: 직원 정보 관리
class EmployeeManager:
    def __init__(self):
        self.calculator = DateCalculator()
    
    def get_employee_age_info(self, birth_date):
        """직원 나이 정보"""
        age_info = self.calculator.calculate_age(birth_date)
        
        # 정년 계산 (60세 기준)
        retirement_age = 60
        years_to_retirement = retirement_age - age_info['international_age']
        
        return {
            'current_age': age_info['international_age'],
            'korean_age': age_info['korean_age'],
            'birthday_this_year': age_info['next_birthday'],
            'years_to_retirement': max(0, years_to_retirement),
            'is_birthday_soon': age_info['days_to_birthday'] <= 7
        }
    
    def check_age_eligibility(self, birth_date, min_age=None, max_age=None):
        """나이 자격 요건 확인"""
        age_info = self.calculator.calculate_age(birth_date)
        age = age_info['international_age']
        
        eligibility = {
            'age': age,
            'eligible': True,
            'reason': None
        }
        
        if min_age and age < min_age:
            eligibility['eligible'] = False
            eligibility['reason'] = f"최소 {min_age}세 이상이어야 합니다"
        
        if max_age and age > max_age:
            eligibility['eligible'] = False
            eligibility['reason'] = f"최대 {max_age}세 이하여야 합니다"
        
        return eligibility

manager = EmployeeManager()
info = manager.get_employee_age_info('1985-03-20')
print(f"현재 나이: {info['current_age']}세")
print(f"정년까지: {info['years_to_retirement']}년")
```

### 9. 시간 형식 변환 (format_duration / parse_duration)

초 단위 시간을 읽기 쉬운 형식으로 변환하거나 그 반대로 변환합니다.

```python
# 초를 읽기 쉬운 형식으로
duration = calculator.format_duration(3665)
print(duration)  # "1시간 1분 5초"

duration = calculator.format_duration(259200)
print(duration)  # "3일"

# 문자열을 초로 변환
seconds = calculator.parse_duration("2d 3h 30m")
print(f"{seconds}초")  # 185400초

seconds = calculator.parse_duration("1h 45m 30s")
print(f"{seconds}초")  # 6330초

# 실제 사용 예제: 작업 시간 추적
class TimeTracker:
    def __init__(self):
        self.calculator = DateCalculator()
        self.tasks = {}
    
    def start_task(self, task_id):
        """작업 시작"""
        self.tasks[task_id] = {
            'start': datetime.now(),
            'end': None,
            'duration': 0
        }
    
    def end_task(self, task_id):
        """작업 종료"""
        if task_id in self.tasks:
            self.tasks[task_id]['end'] = datetime.now()
            delta = self.tasks[task_id]['end'] - self.tasks[task_id]['start']
            self.tasks[task_id]['duration'] = delta.total_seconds()
            
            return self.calculator.format_duration(
                int(self.tasks[task_id]['duration'])
            )
        return None
    
    def get_total_time(self):
        """전체 작업 시간"""
        total_seconds = sum(
            task['duration'] for task in self.tasks.values()
            if task['duration'] > 0
        )
        return self.calculator.format_duration(int(total_seconds))
    
    def estimate_remaining(self, completed_percent, elapsed_time_str):
        """남은 시간 예측"""
        elapsed_seconds = self.calculator.parse_duration(elapsed_time_str)
        
        if completed_percent > 0:
            total_estimated = elapsed_seconds / (completed_percent / 100)
            remaining = total_estimated - elapsed_seconds
            
            return {
                'elapsed': self.calculator.format_duration(int(elapsed_seconds)),
                'remaining': self.calculator.format_duration(int(remaining)),
                'total_estimated': self.calculator.format_duration(int(total_estimated))
            }
        
        return None

tracker = TimeTracker()
# 작업 시뮬레이션
estimate = tracker.estimate_remaining(30, "2h 15m")
print(f"경과: {estimate['elapsed']}")
print(f"남은 시간: {estimate['remaining']}")
print(f"총 예상: {estimate['total_estimated']}")
```

### 10. 기간별 날짜 범위 (get_date_range)

특정 기간의 시작과 끝 날짜를 쉽게 조회합니다.

```python
# 오늘
start, end = calculator.get_date_range('today')
print(f"오늘: {start} ~ {end}")

# 이번 주
start, end = calculator.get_date_range('this_week')
print(f"이번 주: {start} ~ {end}")

# 지난 달
start, end = calculator.get_date_range('last_month')
print(f"지난 달: {start} ~ {end}")

# 올해
start, end = calculator.get_date_range('this_year')
print(f"올해: {start} ~ {end}")

# 특정 날짜 기준
start, end = calculator.get_date_range('this_month', '2024-06-15')
print(f"2024년 6월: {start} ~ {end}")

# 실제 사용 예제: 기간별 데이터 조회
class DataAnalyzer:
    def __init__(self):
        self.calculator = DateCalculator()
    
    def get_period_data(self, period_type, reference_date=None):
        """기간별 데이터 조회"""
        start, end = self.calculator.get_date_range(period_type, reference_date)
        
        # 기간 내 근무일 계산
        business_days = self.calculator.calculate_business_days(start, end)
        
        # 주차 정보 (주간인 경우)
        week_info = None
        if 'week' in period_type:
            week_info = self.calculator.get_week_info(start)
        
        return {
            'period': period_type,
            'start': start,
            'end': end,
            'days': (end - start).days + 1,
            'business_days': business_days,
            'week_info': week_info
        }
    
    def compare_periods(self, current_period, previous_period):
        """기간 비교"""
        current = self.get_period_data(current_period)
        previous = self.get_period_data(previous_period)
        
        return {
            'current': {
                'period': current['period'],
                'range': f"{current['start']} ~ {current['end']}",
                'days': current['days']
            },
            'previous': {
                'period': previous['period'],
                'range': f"{previous['start']} ~ {previous['end']}",
                'days': previous['days']
            },
            'difference_days': current['days'] - previous['days']
        }

analyzer = DataAnalyzer()
data = analyzer.get_period_data('this_month')
print(f"이번 달: {data['start']} ~ {data['end']}")
print(f"근무일: {data['business_days']}일")

comparison = analyzer.compare_periods('this_week', 'last_week')
print(f"이번 주: {comparison['current']['range']}")
print(f"지난 주: {comparison['previous']['range']}")
```

## 실제 사용 예제

### 예제 1: 휴가 관리 시스템

```python
from data_validator.datekit import DateCalculator
from datetime import datetime, date

class VacationManager:
    def __init__(self):
        self.calculator = DateCalculator()
        self.annual_vacation_days = 15  # 연차 기본 일수
    
    def calculate_vacation_days(self, start_date, end_date, include_weekends=False):
        """휴가 일수 계산"""
        if include_weekends:
            # 주말 포함 전체 일수
            total_days = self.calculator.calculate_days_between(start_date, end_date) + 1
            return total_days
        else:
            # 근무일만 계산
            business_days = self.calculator.calculate_business_days(
                start_date, 
                end_date,
                exclude_holidays=True
            )
            return business_days
    
    def check_vacation_availability(self, employee_id, requested_days, used_days):
        """휴가 사용 가능 여부 확인"""
        remaining_days = self.annual_vacation_days - used_days
        
        return {
            'available': remaining_days >= requested_days,
            'requested': requested_days,
            'remaining': remaining_days,
            'after_use': remaining_days - requested_days if remaining_days >= requested_days else 0
        }
    
    def get_vacation_calendar(self, year):
        """연간 휴가 캘린더"""
        calendar = {}
        
        # 각 월별 정보
        for month in range(1, 13):
            month_info = self.calculator.get_month_info(year, month)
            calendar[month] = {
                'month': month_info['month_name'],
                'business_days': month_info['business_days'],
                'total_days': month_info['total_days'],
                'recommended_vacation': []  # 추천 휴가 기간
            }
            
            # 긴 연휴 찾기 (공휴일 전후)
            # 실제로는 더 복잡한 로직 필요
        
        return calendar
    
    def calculate_return_date(self, start_date, vacation_days):
        """복귀일 계산"""
        # 휴가 종료일
        end_date = self.calculator.add_business_days(
            start_date, 
            vacation_days - 1,
            exclude_holidays=True
        )
        
        # 복귀일 (다음 근무일)
        return_date = self.calculator.add_business_days(
            end_date,
            1,
            exclude_holidays=True
        )
        
        return {
            'start': start_date,
            'end': end_date,
            'return': return_date,
            'total_days': vacation_days
        }

# 사용 예
manager = VacationManager()

# 휴가 일수 계산
days = manager.calculate_vacation_days('2024-07-15', '2024-07-19')
print(f"필요한 연차: {days}일")

# 복귀일 계산
return_info = manager.calculate_return_date('2024-07-15', 5)
print(f"휴가: {return_info['start']} ~ {return_info['end']}")
print(f"복귀일: {return_info['return']}")
```

### 예제 2: 프로젝트 마일스톤 관리

```python
from data_validator.datekit import DateCalculator

class MilestoneManager:
    def __init__(self, project_start):
        self.calculator = DateCalculator()
        self.project_start = project_start
        self.milestones = []
    
    def add_milestone(self, name, duration_days, dependencies=None):
        """마일스톤 추가"""
        if dependencies:
            # 의존성이 있는 경우 가장 늦은 종료일 찾기
            latest_end = max(
                m['end_date'] for m in self.milestones 
                if m['name'] in dependencies
            )
            start_date = self.calculator.add_business_days(latest_end, 1)
        else:
            start_date = self.project_start
        
        end_date = self.calculator.add_business_days(
            start_date, 
            duration_days - 1
        )
        
        self.milestones.append({
            'name': name,
            'start_date': start_date,
            'end_date': end_date,
            'duration': duration_days,
            'dependencies': dependencies or []
        })
        
        return {
            'milestone': name,
            'period': f"{start_date} ~ {end_date}",
            'duration': f"{duration_days} 근무일"
        }
    
    def get_project_timeline(self):
        """전체 프로젝트 타임라인"""
        if not self.milestones:
            return None
        
        project_end = max(m['end_date'] for m in self.milestones)
        total_days = self.calculator.calculate_business_days(
            self.project_start,
            project_end
        )
        
        # 각 마일스톤의 진행률 계산 (오늘 기준)
        today = date.today()
        timeline = []
        
        for milestone in self.milestones:
            if today < milestone['start_date']:
                status = 'pending'
                progress = 0
            elif today > milestone['end_date']:
                status = 'completed'
                progress = 100
            else:
                status = 'in_progress'
                elapsed = self.calculator.calculate_business_days(
                    milestone['start_date'],
                    today
                )
                progress = (elapsed / milestone['duration']) * 100
            
            timeline.append({
                'name': milestone['name'],
                'status': status,
                'progress': round(progress, 1),
                'start': milestone['start_date'],
                'end': milestone['end_date']
            })
        
        return {
            'project_duration': total_days,
            'project_end': project_end,
            'milestones': timeline
        }
    
    def calculate_delay_impact(self, milestone_name, delay_days):
        """지연 영향 분석"""
        affected = []
        
        # 해당 마일스톤 찾기
        milestone = next((m for m in self.milestones if m['name'] == milestone_name), None)
        if not milestone:
            return None
        
        # 새로운 종료일
        new_end = self.calculator.add_business_days(
            milestone['end_date'],
            delay_days
        )
        
        # 영향받는 마일스톤 찾기
        for m in self.milestones:
            if milestone_name in m['dependencies']:
                old_start = m['start_date']
                new_start = self.calculator.add_business_days(new_end, 1)
                
                affected.append({
                    'milestone': m['name'],
                    'old_period': f"{old_start} ~ {m['end_date']}",
                    'new_period': f"{new_start} ~ {self.calculator.add_business_days(new_start, m['duration'] - 1)}",
                    'delay': delay_days
                })
        
        return {
            'delayed_milestone': milestone_name,
            'delay_days': delay_days,
            'new_end_date': new_end,
            'affected_milestones': affected
        }

# 사용 예
manager = MilestoneManager('2024-01-15')

# 마일스톤 추가
manager.add_milestone('요구사항 분석', 10)
manager.add_milestone('설계', 15, dependencies=['요구사항 분석'])
manager.add_milestone('개발', 30, dependencies=['설계'])
manager.add_milestone('테스트', 10, dependencies=['개발'])
manager.add_milestone('배포', 5, dependencies=['테스트'])

# 타임라인 조회
timeline = manager.get_project_timeline()
print(f"프로젝트 총 기간: {timeline['project_duration']} 근무일")
print(f"예상 종료일: {timeline['project_end']}")

for milestone in timeline['milestones']:
    print(f"{milestone['name']}: {milestone['status']} ({milestone['progress']}%)")

# 지연 영향 분석
impact = manager.calculate_delay_impact('개발', 5)
print(f"\n개발 5일 지연시:")
for affected in impact['affected_milestones']:
    print(f"  {affected['milestone']}: {affected['new_period']}")
```

### 예제 3: 근태 관리 시스템

```python
from data_validator.datekit import DateCalculator
from datetime import datetime, timedelta

class AttendanceManager:
    def __init__(self):
        self.calculator = DateCalculator()
        self.standard_hours = 8  # 일 표준 근무 시간
        self.core_time_start = 10  # 코어 타임 시작
        self.core_time_end = 16    # 코어 타임 종료
    
    def calculate_working_hours(self, check_in, check_out):
        """근무 시간 계산"""
        if isinstance(check_in, str):
            check_in = datetime.strptime(check_in, '%Y-%m-%d %H:%M:%S')
        if isinstance(check_out, str):
            check_out = datetime.strptime(check_out, '%Y-%m-%d %H:%M:%S')
        
        # 근무 시간 (초)
        work_seconds = (check_out - check_in).total_seconds()
        
        # 점심 시간 제외 (12:00-13:00)
        lunch_start = check_in.replace(hour=12, minute=0, second=0)
        lunch_end = check_in.replace(hour=13, minute=0, second=0)
        
        if check_in < lunch_end and check_out > lunch_start:
            lunch_seconds = min(3600, (lunch_end - lunch_start).total_seconds())
            work_seconds -= lunch_seconds
        
        # 시간으로 변환
        work_hours = work_seconds / 3600
        
        return {
            'check_in': check_in.strftime('%H:%M'),
            'check_out': check_out.strftime('%H:%M'),
            'work_hours': round(work_hours, 2),
            'work_time': self.calculator.format_duration(int(work_seconds)),
            'overtime': max(0, work_hours - self.standard_hours)
        }
    
    def check_late(self, check_in_time, scheduled_time='09:00'):
        """지각 체크"""
        if isinstance(check_in_time, str):
            check_in = datetime.strptime(check_in_time, '%H:%M')
        else:
            check_in = check_in_time
        
        scheduled = datetime.strptime(scheduled_time, '%H:%M')
        
        if check_in > scheduled:
            late_seconds = (check_in - scheduled).total_seconds()
            return {
                'is_late': True,
                'late_minutes': int(late_seconds / 60),
                'late_time': self.calculator.format_duration(int(late_seconds))
            }
        
        return {
            'is_late': False,
            'late_minutes': 0,
            'late_time': None
        }
    
    def calculate_monthly_summary(self, year, month, attendance_records):
        """월간 근태 요약"""
        month_info = self.calculator.get_month_info(year, month)
        
        total_work_hours = 0
        total_overtime = 0
        late_days = 0
        absent_days = 0
        
        for record in attendance_records:
            if record['status'] == 'present':
                hours = self.calculate_working_hours(
                    record['check_in'],
                    record['check_out']
                )
                total_work_hours += hours['work_hours']
                total_overtime += hours['overtime']
                
                # 지각 체크
                late = self.check_late(record['check_in'])
                if late['is_late']:
                    late_days += 1
            
            elif record['status'] == 'absent':
                absent_days += 1
        
        # 근무율 계산
        expected_hours = month_info['business_days'] * self.standard_hours
        attendance_rate = (total_work_hours / expected_hours) * 100 if expected_hours > 0 else 0
        
        return {
            'year': year,
            'month': month,
            'business_days': month_info['business_days'],
            'worked_days': len([r for r in attendance_records if r['status'] == 'present']),
            'absent_days': absent_days,
            'late_days': late_days,
            'total_hours': round(total_work_hours, 2),
            'expected_hours': expected_hours,
            'overtime_hours': round(total_overtime, 2),
            'attendance_rate': round(attendance_rate, 1)
        }
    
    def calculate_flex_time_balance(self, target_hours, actual_hours):
        """유연근무 시간 잔액 계산"""
        balance_seconds = (actual_hours - target_hours) * 3600
        
        if balance_seconds > 0:
            status = 'surplus'
            message = f"{self.calculator.format_duration(int(balance_seconds))} 초과"
        elif balance_seconds < 0:
            status = 'deficit'
            message = f"{self.calculator.format_duration(int(abs(balance_seconds)))} 부족"
        else:
            status = 'balanced'
            message = "정확히 충족"
        
        return {
            'target_hours': target_hours,
            'actual_hours': actual_hours,
            'balance_hours': round((actual_hours - target_hours), 2),
            'status': status,
            'message': message
        }

# 사용 예
manager = AttendanceManager()

# 일일 근무 시간 계산
work = manager.calculate_working_hours(
    '2024-01-15 09:00:00',
    '2024-01-15 18:30:00'
)
print(f"근무 시간: {work['work_time']}")
print(f"초과 근무: {work['overtime']}시간")

# 지각 체크
late = manager.check_late('09:15', '09:00')
if late['is_late']:
    print(f"지각: {late['late_time']}")

# 월간 요약 (샘플 데이터)
records = [
    {'date': '2024-01-15', 'status': 'present', 'check_in': '09:00', 'check_out': '18:00'},
    {'date': '2024-01-16', 'status': 'present', 'check_in': '09:15', 'check_out': '19:00'},
    # ... 더 많은 레코드
]

# summary = manager.calculate_monthly_summary(2024, 1, records)
# print(f"출근율: {summary['attendance_rate']}%")
```

## 한국 공휴일 처리

DateKit은 한국의 주요 공휴일을 자동으로 인식합니다:

```python
# 기본 포함된 한국 공휴일
korean_holidays = {
    '01-01': '신정',
    '03-01': '삼일절',
    '05-05': '어린이날',
    '06-06': '현충일',
    '08-15': '광복절',
    '10-03': '개천절',
    '10-09': '한글날',
    '12-25': '크리스마스'
}

# 음력 공휴일은 custom_holidays로 추가 필요
lunar_holidays_2024 = [
    '2024-02-09',  # 설날 연휴
    '2024-02-10',  # 설날
    '2024-02-11',  # 설날 연휴
    '2024-09-16',  # 추석 연휴
    '2024-09-17',  # 추석
    '2024-09-18',  # 추석 연휴
]

business_days = calculator.calculate_business_days(
    '2024-01-01',
    '2024-12-31',
    exclude_holidays=True,
    custom_holidays=lunar_holidays_2024
)
```

## 성능 고려사항

1. **날짜 객체 재사용**: 반복적인 계산에서는 문자열 대신 date/datetime 객체 사용
2. **캐싱**: 자주 조회하는 월/분기 정보는 캐싱 고려
3. **대량 처리**: 많은 날짜를 처리할 때는 벡터화된 연산 사용

## 시간대 목록

주요 시간대:
- `Asia/Seoul` - 서울
- `Asia/Tokyo` - 도쿄
- `Asia/Shanghai` - 상하이
- `Asia/Singapore` - 싱가포르
- `Europe/London` - 런던
- `Europe/Paris` - 파리
- `America/New_York` - 뉴욕
- `America/Los_Angeles` - 로스앤젤레스
- `UTC` - 협정 세계시

## 자주 묻는 질문

**Q: 음력 날짜도 지원하나요?**
A: 현재는 양력만 지원합니다. 음력 공휴일은 custom_holidays로 추가해야 합니다.

**Q: 다른 국가의 공휴일도 지원하나요?**
A: 기본적으로 한국 공휴일만 내장되어 있습니다. 다른 국가는 custom_holidays를 사용하세요.

**Q: 썸머타임은 자동으로 처리되나요?**
A: zoneinfo를 사용하므로 각 시간대의 썸머타임이 자동으로 처리됩니다.