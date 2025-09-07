"""
DateKit - 날짜/시간 계산 라이브러리
날짜 차이 계산, 근무일 계산, 시간대 변환 등의 기능을 제공합니다.
"""

from datetime import datetime, timedelta, date, time
from typing import List, Optional, Union, Tuple
import calendar
from zoneinfo import ZoneInfo


class DateCalculator:
    """날짜/시간 계산을 위한 메인 클래스"""
    
    def __init__(self, default_timezone: str = 'Asia/Seoul'):
        """
        Args:
            default_timezone: 기본 시간대
        """
        self.default_timezone = default_timezone
        self.korean_holidays = {
            '01-01': '신정',
            '03-01': '삼일절',
            '05-05': '어린이날',
            '06-06': '현충일',
            '08-15': '광복절',
            '10-03': '개천절',
            '10-09': '한글날',
            '12-25': '크리스마스'
        }
    
    def calculate_days_between(self, start_date: Union[str, date, datetime],
                              end_date: Union[str, date, datetime],
                              date_format: str = '%Y-%m-%d') -> int:
        """
        두 날짜 사이의 일수 계산
        
        Args:
            start_date: 시작 날짜
            end_date: 종료 날짜
            date_format: 날짜 형식 (문자열인 경우)
            
        Returns:
            일수 차이
        """
        if isinstance(start_date, str):
            start_date = datetime.strptime(start_date, date_format).date()
        elif isinstance(start_date, datetime):
            start_date = start_date.date()
        
        if isinstance(end_date, str):
            end_date = datetime.strptime(end_date, date_format).date()
        elif isinstance(end_date, datetime):
            end_date = end_date.date()
        
        delta = end_date - start_date
        return delta.days
    
    def calculate_business_days(self, start_date: Union[str, date, datetime],
                               end_date: Union[str, date, datetime],
                               exclude_holidays: bool = True,
                               custom_holidays: List[str] = None) -> int:
        """
        근무일 계산 (주말 및 공휴일 제외)
        
        Args:
            start_date: 시작 날짜
            end_date: 종료 날짜
            exclude_holidays: 공휴일 제외 여부
            custom_holidays: 추가 휴일 리스트 (YYYY-MM-DD 형식)
            
        Returns:
            근무일 수
        """
        if isinstance(start_date, str):
            start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
        elif isinstance(start_date, datetime):
            start_date = start_date.date()
        
        if isinstance(end_date, str):
            end_date = datetime.strptime(end_date, '%Y-%m-%d').date()
        elif isinstance(end_date, datetime):
            end_date = end_date.date()
        
        # 날짜 순서 정렬
        if start_date > end_date:
            start_date, end_date = end_date, start_date
        
        business_days = 0
        current_date = start_date
        
        # 휴일 목록 준비
        holidays = set()
        if exclude_holidays:
            year_range = range(start_date.year, end_date.year + 1)
            for year in year_range:
                for month_day, _ in self.korean_holidays.items():
                    holiday_date = f"{year}-{month_day}"
                    holidays.add(holiday_date)
        
        if custom_holidays:
            holidays.update(custom_holidays)
        
        while current_date <= end_date:
            # 주말이 아니고 공휴일이 아닌 경우
            if current_date.weekday() < 5:  # 월요일=0, 일요일=6
                date_str = current_date.strftime('%Y-%m-%d')
                if date_str not in holidays:
                    business_days += 1
            
            current_date += timedelta(days=1)
        
        return business_days
    
    def add_business_days(self, start_date: Union[str, date, datetime],
                         days: int, exclude_holidays: bool = True) -> date:
        """
        근무일 기준으로 날짜 더하기
        
        Args:
            start_date: 시작 날짜
            days: 추가할 근무일 수
            exclude_holidays: 공휴일 제외 여부
            
        Returns:
            계산된 날짜
        """
        if isinstance(start_date, str):
            current_date = datetime.strptime(start_date, '%Y-%m-%d').date()
        elif isinstance(start_date, datetime):
            current_date = start_date.date()
        else:
            current_date = start_date
        
        days_added = 0
        direction = 1 if days >= 0 else -1
        days = abs(days)
        
        while days_added < days:
            current_date += timedelta(days=direction)
            
            # 주말이 아닌 경우
            if current_date.weekday() < 5:
                # 공휴일 체크
                if exclude_holidays:
                    date_str = current_date.strftime('%m-%d')
                    if date_str not in self.korean_holidays:
                        days_added += 1
                else:
                    days_added += 1
        
        return current_date
    
    def convert_timezone(self, dt: Union[str, datetime],
                        from_tz: str = None,
                        to_tz: str = 'UTC',
                        dt_format: str = '%Y-%m-%d %H:%M:%S') -> datetime:
        """
        시간대 변환
        
        Args:
            dt: 변환할 날짜/시간
            from_tz: 원본 시간대 (None이면 기본 시간대 사용)
            to_tz: 대상 시간대
            dt_format: 날짜/시간 형식 (문자열인 경우)
            
        Returns:
            변환된 datetime 객체
        """
        if isinstance(dt, str):
            dt = datetime.strptime(dt, dt_format)
        
        if from_tz is None:
            from_tz = self.default_timezone
        
        # 시간대 정보가 없는 경우 추가
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=ZoneInfo(from_tz))
        
        # 대상 시간대로 변환
        return dt.astimezone(ZoneInfo(to_tz))
    
    def get_week_info(self, target_date: Union[str, date, datetime] = None) -> dict:
        """
        주차 정보 조회
        
        Args:
            target_date: 대상 날짜 (None이면 오늘)
            
        Returns:
            주차 정보 딕셔너리
        """
        if target_date is None:
            target_date = date.today()
        elif isinstance(target_date, str):
            target_date = datetime.strptime(target_date, '%Y-%m-%d').date()
        elif isinstance(target_date, datetime):
            target_date = target_date.date()
        
        year = target_date.year
        week_number = target_date.isocalendar()[1]
        weekday = target_date.weekday()
        
        # 주의 시작과 끝 계산
        week_start = target_date - timedelta(days=weekday)
        week_end = week_start + timedelta(days=6)
        
        weekday_names = ['월요일', '화요일', '수요일', '목요일', '금요일', '토요일', '일요일']
        
        return {
            'year': year,
            'week_number': week_number,
            'weekday': weekday,
            'weekday_name': weekday_names[weekday],
            'week_start': week_start,
            'week_end': week_end,
            'is_weekend': weekday >= 5
        }
    
    def get_month_info(self, year: int = None, month: int = None) -> dict:
        """
        월 정보 조회
        
        Args:
            year: 연도 (None이면 현재 연도)
            month: 월 (None이면 현재 월)
            
        Returns:
            월 정보 딕셔너리
        """
        if year is None:
            year = datetime.now().year
        if month is None:
            month = datetime.now().month
        
        first_day = date(year, month, 1)
        last_day_num = calendar.monthrange(year, month)[1]
        last_day = date(year, month, last_day_num)
        
        # 근무일 계산
        business_days = self.calculate_business_days(first_day, last_day)
        
        return {
            'year': year,
            'month': month,
            'month_name': calendar.month_name[month],
            'first_day': first_day,
            'last_day': last_day,
            'total_days': last_day_num,
            'business_days': business_days,
            'first_weekday': first_day.weekday(),
            'weeks_in_month': len(calendar.monthcalendar(year, month))
        }
    
    def get_quarter_info(self, target_date: Union[str, date, datetime] = None) -> dict:
        """
        분기 정보 조회
        
        Args:
            target_date: 대상 날짜 (None이면 오늘)
            
        Returns:
            분기 정보 딕셔너리
        """
        if target_date is None:
            target_date = date.today()
        elif isinstance(target_date, str):
            target_date = datetime.strptime(target_date, '%Y-%m-%d').date()
        elif isinstance(target_date, datetime):
            target_date = target_date.date()
        
        year = target_date.year
        month = target_date.month
        
        # 분기 계산
        quarter = (month - 1) // 3 + 1
        quarter_start_month = (quarter - 1) * 3 + 1
        quarter_end_month = quarter * 3
        
        quarter_start = date(year, quarter_start_month, 1)
        quarter_end = date(year, quarter_end_month, 
                          calendar.monthrange(year, quarter_end_month)[1])
        
        return {
            'year': year,
            'quarter': quarter,
            'quarter_start': quarter_start,
            'quarter_end': quarter_end,
            'months': list(range(quarter_start_month, quarter_end_month + 1)),
            'total_days': (quarter_end - quarter_start).days + 1,
            'business_days': self.calculate_business_days(quarter_start, quarter_end)
        }
    
    def calculate_age(self, birth_date: Union[str, date, datetime],
                     reference_date: Union[str, date, datetime] = None) -> dict:
        """
        나이 계산
        
        Args:
            birth_date: 생년월일
            reference_date: 기준 날짜 (None이면 오늘)
            
        Returns:
            나이 정보 딕셔너리
        """
        if isinstance(birth_date, str):
            birth_date = datetime.strptime(birth_date, '%Y-%m-%d').date()
        elif isinstance(birth_date, datetime):
            birth_date = birth_date.date()
        
        if reference_date is None:
            reference_date = date.today()
        elif isinstance(reference_date, str):
            reference_date = datetime.strptime(reference_date, '%Y-%m-%d').date()
        elif isinstance(reference_date, datetime):
            reference_date = reference_date.date()
        
        # 만 나이 계산
        age = reference_date.year - birth_date.year
        if reference_date.month < birth_date.month or \
           (reference_date.month == birth_date.month and reference_date.day < birth_date.day):
            age -= 1
        
        # 한국 나이 계산
        korean_age = reference_date.year - birth_date.year + 1
        
        # 다음 생일까지 남은 일수
        this_year_birthday = date(reference_date.year, birth_date.month, birth_date.day)
        if this_year_birthday < reference_date:
            next_birthday = date(reference_date.year + 1, birth_date.month, birth_date.day)
        else:
            next_birthday = this_year_birthday
        
        days_to_birthday = (next_birthday - reference_date).days
        
        return {
            'international_age': age,
            'korean_age': korean_age,
            'birth_date': birth_date,
            'next_birthday': next_birthday,
            'days_to_birthday': days_to_birthday,
            'total_days_lived': (reference_date - birth_date).days
        }
    
    def format_duration(self, seconds: int) -> str:
        """
        초를 읽기 쉬운 형식으로 변환
        
        Args:
            seconds: 초 단위 시간
            
        Returns:
            형식화된 문자열
        """
        if seconds < 0:
            return "Invalid duration"
        
        days = seconds // 86400
        hours = (seconds % 86400) // 3600
        minutes = (seconds % 3600) // 60
        secs = seconds % 60
        
        parts = []
        if days > 0:
            parts.append(f"{days}일")
        if hours > 0:
            parts.append(f"{hours}시간")
        if minutes > 0:
            parts.append(f"{minutes}분")
        if secs > 0 or not parts:
            parts.append(f"{secs}초")
        
        return " ".join(parts)
    
    def parse_duration(self, duration_str: str) -> int:
        """
        시간 문자열을 초로 변환
        예: "2d 3h 30m" -> 초
        
        Args:
            duration_str: 시간 문자열
            
        Returns:
            초 단위 시간
        """
        total_seconds = 0
        
        # 패턴 매칭
        patterns = {
            'd': 86400,  # days
            'h': 3600,   # hours
            'm': 60,     # minutes
            's': 1       # seconds
        }
        
        import re
        for unit, multiplier in patterns.items():
            match = re.search(rf'(\d+){unit}', duration_str.lower())
            if match:
                total_seconds += int(match.group(1)) * multiplier
        
        return total_seconds
    
    def get_date_range(self, period: str, reference_date: Union[str, date, datetime] = None) -> Tuple[date, date]:
        """
        기간별 날짜 범위 조회
        
        Args:
            period: 기간 ('today', 'yesterday', 'this_week', 'last_week', 
                    'this_month', 'last_month', 'this_year', 'last_year')
            reference_date: 기준 날짜
            
        Returns:
            (시작일, 종료일) 튜플
        """
        if reference_date is None:
            ref_date = date.today()
        elif isinstance(reference_date, str):
            ref_date = datetime.strptime(reference_date, '%Y-%m-%d').date()
        elif isinstance(reference_date, datetime):
            ref_date = reference_date.date()
        else:
            ref_date = reference_date
        
        if period == 'today':
            return (ref_date, ref_date)
        
        elif period == 'yesterday':
            yesterday = ref_date - timedelta(days=1)
            return (yesterday, yesterday)
        
        elif period == 'this_week':
            week_start = ref_date - timedelta(days=ref_date.weekday())
            week_end = week_start + timedelta(days=6)
            return (week_start, week_end)
        
        elif period == 'last_week':
            last_week_end = ref_date - timedelta(days=ref_date.weekday() + 1)
            last_week_start = last_week_end - timedelta(days=6)
            return (last_week_start, last_week_end)
        
        elif period == 'this_month':
            month_start = date(ref_date.year, ref_date.month, 1)
            month_end = date(ref_date.year, ref_date.month,
                           calendar.monthrange(ref_date.year, ref_date.month)[1])
            return (month_start, month_end)
        
        elif period == 'last_month':
            if ref_date.month == 1:
                last_month_start = date(ref_date.year - 1, 12, 1)
                last_month_end = date(ref_date.year - 1, 12, 31)
            else:
                last_month_start = date(ref_date.year, ref_date.month - 1, 1)
                last_month_end = date(ref_date.year, ref_date.month - 1,
                                    calendar.monthrange(ref_date.year, ref_date.month - 1)[1])
            return (last_month_start, last_month_end)
        
        elif period == 'this_year':
            year_start = date(ref_date.year, 1, 1)
            year_end = date(ref_date.year, 12, 31)
            return (year_start, year_end)
        
        elif period == 'last_year':
            year_start = date(ref_date.year - 1, 1, 1)
            year_end = date(ref_date.year - 1, 12, 31)
            return (year_start, year_end)
        
        else:
            raise ValueError(f"Unknown period: {period}")