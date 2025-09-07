# GitHub 레포지토리 설정 가이드

## 1. GitHub에서 레포지토리 생성

1. GitHub.com에 로그인
2. 우측 상단 '+' 버튼 클릭 → 'New repository' 선택
3. 다음 정보 입력:
   - Repository name: `data-validator`
   - Description: `Python libraries for text processing, data validation, file management, and date/time calculations`
   - Public 선택
   - README 파일 추가 체크 해제 (이미 있음)
4. 'Create repository' 클릭

## 2. 로컬 레포지토리를 GitHub에 연결

레포지토리 생성 후 나타나는 화면에서 아래 명령어를 복사하여 실행:

```bash
# GitHub 레포지토리를 원격 저장소로 추가
git remote add origin https://github.com/YOUR_USERNAME/data-validator.git

# 메인 브랜치로 변경 (필요한 경우)
git branch -M main

# GitHub에 푸시
git push -u origin main
```

## 3. 대체 방법 (SSH 사용)

SSH 키가 설정되어 있다면:

```bash
git remote add origin git@github.com:YOUR_USERNAME/data-validator.git
git branch -M main
git push -u origin main
```

## 4. 현재 상태 확인

```bash
# 원격 저장소 확인
git remote -v

# 브랜치 확인
git branch

# 상태 확인
git status
```

## 5. 이미 커밋된 내용

초기 커밋이 완료되어 있으며, 다음 파일들이 포함되어 있습니다:

### 라이브러리 코드
- `src/data_validator/textkit.py` - 텍스트 처리 라이브러리
- `src/data_validator/validator.py` - 데이터 검증 라이브러리
- `src/data_validator/fileutils.py` - 파일 관리 유틸리티
- `src/data_validator/datekit.py` - 날짜/시간 계산 라이브러리

### 문서
- `docs/textkit.md` - TextKit 상세 문서
- `docs/validator.md` - Validator 상세 문서
- `docs/fileutils.md` - FileUtils 상세 문서
- `docs/datekit.md` - DateKit 상세 문서
- `docs/api_reference.md` - API 레퍼런스
- `docs/index.md` - 메인 문서

### 기타
- `example_usage.py` - 사용 예제
- `README.md` - 프로젝트 설명
- `requirements.txt` - 의존성 (표준 라이브러리만 사용)

## 6. 추가 설정 (선택사항)

### GitHub Pages로 문서 호스팅

1. GitHub 레포지토리 → Settings → Pages
2. Source: Deploy from a branch
3. Branch: main, Folder: /docs
4. Save

### Topics 추가

레포지토리 페이지에서 톱니바퀴 아이콘 클릭 후 Topics 추가:
- `python`
- `validation`
- `text-processing`
- `file-management`
- `date-time`
- `utilities`

### README 배지 추가

README.md 상단에 추가 가능:

```markdown
![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
```

## 문제 해결

### Permission denied 오류
```bash
# HTTPS로 변경
git remote set-url origin https://github.com/YOUR_USERNAME/data-validator.git

# 또는 Personal Access Token 사용
# GitHub Settings → Developer settings → Personal access tokens
```

### 브랜치 이름 문제
```bash
# main으로 변경
git branch -M main
```

YOUR_USERNAME을 실제 GitHub 사용자명으로 변경하여 사용하세요!