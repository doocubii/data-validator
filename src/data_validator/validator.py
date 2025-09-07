"""
Validator - 데이터 검증 라이브러리
이메일, 전화번호, URL 등 다양한 형식 검증 기능을 제공합니다.
"""

import re
from typing import Optional, Dict, Any, List
from datetime import datetime
import json


class DataValidator:
    """데이터 검증을 위한 메인 클래스"""
    
    def __init__(self):
        self.error_messages = {
            'email': '올바른 이메일 형식이 아닙니다.',
            'phone': '올바른 전화번호 형식이 아닙니다.',
            'url': '올바른 URL 형식이 아닙니다.',
            'ip': '올바른 IP 주소 형식이 아닙니다.',
            'credit_card': '올바른 신용카드 번호가 아닙니다.',
            'korean_id': '올바른 주민등록번호 형식이 아닙니다.',
            'business_number': '올바른 사업자등록번호가 아닙니다.',
            'postal_code': '올바른 우편번호 형식이 아닙니다.'
        }
    
    def validate_email(self, email: str) -> bool:
        """
        이메일 주소 검증
        
        Args:
            email: 검증할 이메일 주소
            
        Returns:
            유효성 여부
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    def validate_phone(self, phone: str, country: str = 'KR') -> bool:
        """
        전화번호 검증
        
        Args:
            phone: 검증할 전화번호
            country: 국가 코드 (KR, US 등)
            
        Returns:
            유효성 여부
        """
        # 숫자만 추출
        digits = re.sub(r'\D', '', phone)
        
        if country == 'KR':
            # 한국 전화번호 패턴
            patterns = [
                r'^01[0-9]{8,9}$',  # 휴대폰
                r'^0[2-9][0-9]{7,8}$',  # 지역번호
                r'^(070|080)[0-9]{7,8}$'  # 인터넷전화
            ]
            return any(re.match(pattern, digits) for pattern in patterns)
        
        elif country == 'US':
            # 미국 전화번호 (10자리)
            return bool(re.match(r'^[2-9]\d{9}$', digits))
        
        return False
    
    def validate_url(self, url: str, require_protocol: bool = True) -> bool:
        """
        URL 검증
        
        Args:
            url: 검증할 URL
            require_protocol: 프로토콜(http/https) 필수 여부
            
        Returns:
            유효성 여부
        """
        if require_protocol:
            pattern = r'^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(?:/[^\\s]*)?$'
        else:
            pattern = r'^(?:https?://)?[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(?:/[^\\s]*)?$'
        
        return bool(re.match(pattern, url))
    
    def validate_ip(self, ip: str, version: int = 4) -> bool:
        """
        IP 주소 검증
        
        Args:
            ip: 검증할 IP 주소
            version: IP 버전 (4 또는 6)
            
        Returns:
            유효성 여부
        """
        if version == 4:
            # IPv4 패턴
            pattern = r'^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$'
        elif version == 6:
            # IPv6 패턴 (간소화)
            pattern = r'^(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}$'
        else:
            return False
        
        return bool(re.match(pattern, ip))
    
    def validate_credit_card(self, card_number: str) -> bool:
        """
        신용카드 번호 검증 (Luhn 알고리즘)
        
        Args:
            card_number: 검증할 카드 번호
            
        Returns:
            유효성 여부
        """
        # 숫자만 추출
        card_number = re.sub(r'\D', '', card_number)
        
        if not card_number or len(card_number) < 13 or len(card_number) > 19:
            return False
        
        # Luhn 알고리즘
        def luhn_checksum(card_num):
            def digits_of(n):
                return [int(d) for d in str(n)]
            
            digits = digits_of(card_num)
            odd_digits = digits[-1::-2]
            even_digits = digits[-2::-2]
            
            checksum = sum(odd_digits)
            for d in even_digits:
                checksum += sum(digits_of(d * 2))
            
            return checksum % 10
        
        return luhn_checksum(card_number) == 0
    
    def validate_korean_id(self, id_number: str) -> bool:
        """
        한국 주민등록번호 검증
        
        Args:
            id_number: 주민등록번호 (하이픈 포함 또는 제외)
            
        Returns:
            유효성 여부
        """
        # 숫자만 추출
        id_number = re.sub(r'\D', '', id_number)
        
        if len(id_number) != 13:
            return False
        
        # 체크섬 검증
        multipliers = [2, 3, 4, 5, 6, 7, 8, 9, 2, 3, 4, 5]
        checksum = 0
        
        for i in range(12):
            checksum += int(id_number[i]) * multipliers[i]
        
        check_digit = (11 - (checksum % 11)) % 10
        
        return check_digit == int(id_number[12])
    
    def validate_business_number(self, business_number: str) -> bool:
        """
        한국 사업자등록번호 검증
        
        Args:
            business_number: 사업자등록번호
            
        Returns:
            유효성 여부
        """
        # 숫자만 추출
        business_number = re.sub(r'\D', '', business_number)
        
        if len(business_number) != 10:
            return False
        
        # 체크섬 검증
        multipliers = [1, 3, 7, 1, 3, 7, 1, 3, 5]
        checksum = 0
        
        for i in range(9):
            checksum += int(business_number[i]) * multipliers[i]
        
        checksum += int(business_number[8]) * 5 // 10
        check_digit = (10 - (checksum % 10)) % 10
        
        return check_digit == int(business_number[9])
    
    def validate_postal_code(self, postal_code: str, country: str = 'KR') -> bool:
        """
        우편번호 검증
        
        Args:
            postal_code: 우편번호
            country: 국가 코드
            
        Returns:
            유효성 여부
        """
        if country == 'KR':
            # 한국 우편번호 (5자리)
            pattern = r'^\d{5}$'
        elif country == 'US':
            # 미국 우편번호 (5자리 또는 5+4 형식)
            pattern = r'^\d{5}(?:-\d{4})?$'
        else:
            return False
        
        postal_code = re.sub(r'\s', '', postal_code)
        return bool(re.match(pattern, postal_code))
    
    def validate_password(self, password: str, min_length: int = 8,
                         require_uppercase: bool = True,
                         require_lowercase: bool = True,
                         require_digit: bool = True,
                         require_special: bool = True) -> Dict[str, Any]:
        """
        비밀번호 강도 검증
        
        Args:
            password: 검증할 비밀번호
            min_length: 최소 길이
            require_uppercase: 대문자 필수 여부
            require_lowercase: 소문자 필수 여부
            require_digit: 숫자 필수 여부
            require_special: 특수문자 필수 여부
            
        Returns:
            검증 결과 딕셔너리
        """
        errors = []
        
        if len(password) < min_length:
            errors.append(f'비밀번호는 최소 {min_length}자 이상이어야 합니다.')
        
        if require_uppercase and not re.search(r'[A-Z]', password):
            errors.append('대문자를 포함해야 합니다.')
        
        if require_lowercase and not re.search(r'[a-z]', password):
            errors.append('소문자를 포함해야 합니다.')
        
        if require_digit and not re.search(r'\d', password):
            errors.append('숫자를 포함해야 합니다.')
        
        if require_special and not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            errors.append('특수문자를 포함해야 합니다.')
        
        # 비밀번호 강도 계산
        strength = 0
        if len(password) >= 8:
            strength += 1
        if len(password) >= 12:
            strength += 1
        if re.search(r'[a-z]', password):
            strength += 1
        if re.search(r'[A-Z]', password):
            strength += 1
        if re.search(r'\d', password):
            strength += 1
        if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            strength += 1
        
        strength_levels = {
            0: 'very_weak',
            1: 'weak',
            2: 'weak',
            3: 'medium',
            4: 'medium',
            5: 'strong',
            6: 'very_strong'
        }
        
        return {
            'valid': len(errors) == 0,
            'errors': errors,
            'strength': strength_levels.get(strength, 'very_weak'),
            'score': strength
        }
    
    def validate_json(self, json_str: str) -> Dict[str, Any]:
        """
        JSON 문자열 검증
        
        Args:
            json_str: JSON 문자열
            
        Returns:
            검증 결과 딕셔너리
        """
        try:
            parsed = json.loads(json_str)
            return {
                'valid': True,
                'data': parsed,
                'error': None
            }
        except json.JSONDecodeError as e:
            return {
                'valid': False,
                'data': None,
                'error': str(e)
            }
    
    def validate_date(self, date_str: str, format: str = '%Y-%m-%d') -> bool:
        """
        날짜 형식 검증
        
        Args:
            date_str: 날짜 문자열
            format: 날짜 형식
            
        Returns:
            유효성 여부
        """
        try:
            datetime.strptime(date_str, format)
            return True
        except ValueError:
            return False
    
    def batch_validate(self, data: Dict[str, str], rules: Dict[str, str]) -> Dict[str, Dict[str, Any]]:
        """
        여러 데이터를 한번에 검증
        
        Args:
            data: 검증할 데이터 딕셔너리
            rules: 각 필드에 대한 검증 규칙
            
        Returns:
            각 필드별 검증 결과
        """
        results = {}
        
        for field, value in data.items():
            if field in rules:
                rule = rules[field]
                
                if rule == 'email':
                    valid = self.validate_email(value)
                elif rule == 'phone':
                    valid = self.validate_phone(value)
                elif rule == 'url':
                    valid = self.validate_url(value)
                elif rule == 'ip':
                    valid = self.validate_ip(value)
                elif rule == 'credit_card':
                    valid = self.validate_credit_card(value)
                else:
                    valid = False
                
                results[field] = {
                    'valid': valid,
                    'value': value,
                    'error': None if valid else self.error_messages.get(rule, '검증 실패')
                }
        
        return results