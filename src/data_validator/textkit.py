"""
TextKit - 텍스트 처리 라이브러리
텍스트 정제, 단어 추출, 간단한 분석 기능을 제공합니다.
"""

import re
from collections import Counter
from typing import List, Dict, Optional
import unicodedata


class TextProcessor:
    """텍스트 처리를 위한 메인 클래스"""
    
    def __init__(self):
        self.stop_words_ko = {
            '의', '가', '이', '은', '들', '는', '좀', '잘', '걍', '과',
            '도', '를', '으로', '자', '에', '와', '한', '하다', '을', '를'
        }
        self.stop_words_en = {
            'the', 'is', 'at', 'which', 'on', 'a', 'an', 'as', 'are',
            'was', 'were', 'have', 'has', 'had', 'do', 'does', 'did'
        }
        
    def clean_text(self, text: str, remove_special_chars: bool = True,
                   remove_numbers: bool = False, lowercase: bool = True) -> str:
        """
        텍스트 정제 함수
        
        Args:
            text: 정제할 텍스트
            remove_special_chars: 특수문자 제거 여부
            remove_numbers: 숫자 제거 여부
            lowercase: 소문자 변환 여부
            
        Returns:
            정제된 텍스트
        """
        # 유니코드 정규화
        text = unicodedata.normalize('NFKC', text)
        
        # HTML 태그 제거
        text = re.sub(r'<[^>]+>', '', text)
        
        # URL 제거
        text = re.sub(r'http\S+|www.\S+', '', text)
        
        # 이메일 제거
        text = re.sub(r'\S+@\S+', '', text)
        
        # 특수문자 제거
        if remove_special_chars:
            text = re.sub(r'[^\w\s가-힣]', ' ', text)
        
        # 숫자 제거
        if remove_numbers:
            text = re.sub(r'\d+', '', text)
        
        # 여러 공백을 하나로
        text = re.sub(r'\s+', ' ', text)
        
        # 소문자 변환
        if lowercase:
            text = text.lower()
        
        return text.strip()
    
    def extract_words(self, text: str, language: str = 'auto') -> List[str]:
        """
        텍스트에서 단어 추출
        
        Args:
            text: 입력 텍스트
            language: 언어 ('ko', 'en', 'auto')
            
        Returns:
            단어 리스트
        """
        # 텍스트 정제
        cleaned = self.clean_text(text)
        
        # 언어 자동 감지
        if language == 'auto':
            korean_ratio = len(re.findall(r'[가-힣]', cleaned)) / max(len(cleaned), 1)
            language = 'ko' if korean_ratio > 0.3 else 'en'
        
        if language == 'ko':
            # 한국어: 공백과 한글 기준으로 분리
            words = re.findall(r'[가-힣]+|\w+', cleaned)
        else:
            # 영어: 공백 기준으로 분리
            words = cleaned.split()
        
        return words
    
    def word_frequency(self, text: str, top_n: int = 10,
                       remove_stopwords: bool = True) -> Dict[str, int]:
        """
        단어 빈도 계산
        
        Args:
            text: 입력 텍스트
            top_n: 상위 N개 단어 반환
            remove_stopwords: 불용어 제거 여부
            
        Returns:
            단어별 빈도 딕셔너리
        """
        words = self.extract_words(text)
        
        # 불용어 제거
        if remove_stopwords:
            stop_words = self.stop_words_ko | self.stop_words_en
            words = [w for w in words if w not in stop_words and len(w) > 1]
        
        # 빈도 계산
        counter = Counter(words)
        
        if top_n:
            return dict(counter.most_common(top_n))
        return dict(counter)
    
    def sentiment_analysis(self, text: str) -> Dict[str, float]:
        """
        간단한 감정 분석 (규칙 기반)
        
        Args:
            text: 분석할 텍스트
            
        Returns:
            감정 점수 딕셔너리
        """
        positive_words = {
            '좋다', '훌륭하다', '최고', '완벽', '사랑', '행복', '감사',
            'good', 'great', 'excellent', 'perfect', 'love', 'happy', 'amazing'
        }
        
        negative_words = {
            '나쁘다', '싫다', '최악', '실망', '화나다', '슬프다', '짜증',
            'bad', 'terrible', 'worst', 'hate', 'angry', 'sad', 'awful'
        }
        
        words = self.extract_words(text.lower())
        
        positive_score = sum(1 for word in words if word in positive_words)
        negative_score = sum(1 for word in words if word in negative_words)
        total_words = len(words)
        
        if total_words == 0:
            return {'positive': 0.0, 'negative': 0.0, 'neutral': 1.0}
        
        positive_ratio = positive_score / total_words
        negative_ratio = negative_score / total_words
        neutral_ratio = 1.0 - (positive_ratio + negative_ratio)
        
        return {
            'positive': round(positive_ratio, 3),
            'negative': round(negative_ratio, 3),
            'neutral': round(neutral_ratio, 3)
        }
    
    def text_statistics(self, text: str) -> Dict[str, int]:
        """
        텍스트 통계 정보
        
        Args:
            text: 입력 텍스트
            
        Returns:
            통계 정보 딕셔너리
        """
        words = self.extract_words(text)
        sentences = re.split(r'[.!?]+', text)
        sentences = [s for s in sentences if s.strip()]
        
        return {
            'total_chars': len(text),
            'total_chars_no_space': len(text.replace(' ', '')),
            'total_words': len(words),
            'unique_words': len(set(words)),
            'total_sentences': len(sentences),
            'avg_word_length': round(sum(len(w) for w in words) / max(len(words), 1), 2),
            'avg_sentence_length': round(len(words) / max(len(sentences), 1), 2)
        }
    
    def extract_emails(self, text: str) -> List[str]:
        """텍스트에서 이메일 추출"""
        pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        return re.findall(pattern, text)
    
    def extract_urls(self, text: str) -> List[str]:
        """텍스트에서 URL 추출"""
        pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        return re.findall(pattern, text)
    
    def extract_phone_numbers(self, text: str) -> List[str]:
        """텍스트에서 전화번호 추출 (한국 형식)"""
        patterns = [
            r'\d{3}-\d{3,4}-\d{4}',  # 010-1234-5678
            r'\d{2,3}-\d{3,4}-\d{4}',  # 02-1234-5678
            r'\d{10,11}'  # 01012345678
        ]
        
        results = []
        for pattern in patterns:
            results.extend(re.findall(pattern, text))
        return results