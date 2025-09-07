# FileUtils - 파일 관리 유틸리티

## 개요

FileUtils는 파일 및 디렉토리 관리를 위한 포괄적인 Python 라이브러리입니다. 파일 복사, 이동, 압축, 백업 등의 일반적인 파일 작업을 안전하고 효율적으로 수행할 수 있으며, 모든 작업에 대한 로깅과 에러 처리를 제공합니다.

## 주요 기능

- **파일 작업**: 복사, 이동, 삭제 (안전 삭제 포함)
- **백업 관리**: 타임스탬프 기반 자동 백업
- **압축/해제**: ZIP, TAR, TAR.GZ 형식 지원
- **파일 정보**: 메타데이터, 체크섬, 크기 정보
- **디렉토리 동기화**: 양방향 디렉토리 동기화
- **파일 검색**: 패턴 기반 파일 검색
- **로깅**: 모든 작업에 대한 상세 로깅
- **에러 처리**: 안전한 에러 처리 및 복구

## 설치 및 임포트

```python
from data_validator.fileutils import FileManager

# 기본 인스턴스 생성
manager = FileManager()

# 로그 파일 지정
manager = FileManager(log_file='file_operations.log')
```

## 상세 사용법

### 1. 파일 복사 (copy_file)

파일을 안전하게 복사하며, 메타데이터(수정 시간, 권한 등)를 보존합니다.

```python
manager = FileManager()

# 기본 복사
success = manager.copy_file(
    source='/path/to/source.txt',
    destination='/path/to/destination.txt'
)
if success:
    print("파일 복사 성공")

# 디렉토리로 복사 (파일명 유지)
manager.copy_file(
    source='/path/to/document.pdf',
    destination='/backup/folder/'  # 디렉토리로 복사
)

# 덮어쓰기 옵션
manager.copy_file(
    source='/path/to/source.txt',
    destination='/path/to/existing.txt',
    overwrite=True  # 기존 파일 덮어쓰기
)

# 실제 사용 예제: 설정 파일 백업
def backup_config_file(config_path):
    manager = FileManager()
    backup_dir = '/etc/backup/'
    
    # 백업 디렉토리 생성
    Path(backup_dir).mkdir(exist_ok=True)
    
    # 타임스탬프 추가
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = Path(config_path).name
    backup_path = f"{backup_dir}{filename}.{timestamp}"
    
    if manager.copy_file(config_path, backup_path):
        return f"설정 파일 백업 완료: {backup_path}"
    else:
        return "백업 실패"
```

**매개변수:**
- `source` (str): 원본 파일 경로
- `destination` (str): 대상 경로 (파일 또는 디렉토리)
- `overwrite` (bool, 기본값: False): 덮어쓰기 허용 여부

### 2. 파일 이동 (move_file)

파일을 다른 위치로 이동하거나 이름을 변경합니다.

```python
# 파일 이동
manager.move_file(
    source='/downloads/file.zip',
    destination='/archives/file.zip'
)

# 파일 이름 변경
manager.move_file(
    source='/documents/old_name.txt',
    destination='/documents/new_name.txt'
)

# 다른 디렉토리로 이동
manager.move_file(
    source='/temp/processing.dat',
    destination='/completed/',  # 디렉토리로 이동
    overwrite=True
)

# 실제 사용 예제: 처리 완료 파일 정리
def organize_processed_files(source_dir, archive_dir):
    manager = FileManager()
    processed_count = 0
    
    # 처리된 파일 패턴
    files = manager.find_files(source_dir, '*.processed')
    
    for file in files:
        # 연도별 폴더 생성
        file_date = datetime.fromtimestamp(Path(file).stat().st_mtime)
        year_folder = f"{archive_dir}/{file_date.year}"
        Path(year_folder).mkdir(parents=True, exist_ok=True)
        
        # 파일 이동
        if manager.move_file(file, year_folder):
            processed_count += 1
    
    return f"{processed_count}개 파일 정리 완료"
```

### 3. 파일 삭제 (delete_file)

파일이나 디렉토리를 안전하게 삭제합니다.

```python
# 일반 삭제
manager.delete_file('/temp/temporary.txt')

# 디렉토리 삭제 (하위 파일 포함)
manager.delete_file('/temp/old_folder')

# 안전 삭제 (파일 내용을 랜덤 데이터로 덮어쓴 후 삭제)
manager.delete_file(
    '/sensitive/confidential.dat',
    secure=True  # 복구 불가능하게 삭제
)

# 실제 사용 예제: 임시 파일 정리
def cleanup_temp_files(temp_dir, days_old=7):
    manager = FileManager()
    deleted_files = []
    current_time = datetime.now()
    
    for file_path in Path(temp_dir).glob('*'):
        if file_path.is_file():
            # 파일 수정 시간 확인
            file_time = datetime.fromtimestamp(file_path.stat().st_mtime)
            age = (current_time - file_time).days
            
            if age > days_old:
                if manager.delete_file(str(file_path)):
                    deleted_files.append(file_path.name)
    
    return {
        "deleted_count": len(deleted_files),
        "deleted_files": deleted_files
    }
```

### 4. 백업 생성 (create_backup)

파일이나 디렉토리의 백업을 자동으로 생성합니다.

```python
# 기본 백업 (타임스탬프 포함)
backup_path = manager.create_backup('/important/data.db')
print(f"백업 생성: {backup_path}")
# 출력: /important/backups/data_20240115_143022.db

# 백업 디렉토리 지정
backup_path = manager.create_backup(
    source='/config/app.conf',
    backup_dir='/backup/configs/'
)

# 타임스탬프 없이 백업
backup_path = manager.create_backup(
    source='/data/current.csv',
    backup_dir='/backup/',
    timestamp=False  # current_backup.csv로 생성
)

# 디렉토리 백업
backup_path = manager.create_backup('/project/src/')
# 전체 디렉토리가 백업됨

# 실제 사용 예제: 자동 백업 시스템
class AutoBackupSystem:
    def __init__(self, backup_dir='/backups'):
        self.manager = FileManager()
        self.backup_dir = backup_dir
    
    def backup_database(self, db_path):
        """데이터베이스 일일 백업"""
        today = datetime.now().strftime('%Y%m%d')
        daily_backup_dir = f"{self.backup_dir}/daily/{today}"
        
        backup_path = self.manager.create_backup(
            source=db_path,
            backup_dir=daily_backup_dir
        )
        
        if backup_path:
            # 백업 검증
            original_checksum = self.manager.calculate_checksum(db_path)
            backup_checksum = self.manager.calculate_checksum(backup_path)
            
            if original_checksum == backup_checksum:
                return {
                    "status": "success",
                    "backup_path": backup_path,
                    "checksum": original_checksum
                }
        
        return {"status": "failed"}
    
    def rotate_backups(self, keep_days=30):
        """오래된 백업 삭제"""
        cutoff_date = datetime.now() - timedelta(days=keep_days)
        deleted_count = 0
        
        for backup_file in Path(self.backup_dir).rglob('*'):
            if backup_file.is_file():
                file_date = datetime.fromtimestamp(backup_file.stat().st_mtime)
                if file_date < cutoff_date:
                    if self.manager.delete_file(str(backup_file)):
                        deleted_count += 1
        
        return f"{deleted_count}개의 오래된 백업 삭제"
```

### 5. 파일 압축 (compress_files)

여러 파일을 하나의 압축 파일로 만듭니다.

```python
# ZIP 압축
manager.compress_files(
    files=['/doc1.txt', '/doc2.txt', '/images/'],
    output='/archive.zip',
    format='zip',
    compression_level=6  # 0-9, 높을수록 압축률 높음
)

# TAR.GZ 압축
manager.compress_files(
    files=['/project/src/', '/project/docs/'],
    output='/project_backup.tar.gz',
    format='tar.gz'
)

# 실제 사용 예제: 프로젝트 배포 패키지 생성
def create_release_package(version):
    manager = FileManager()
    
    # 포함할 파일들
    files_to_include = [
        'src/',
        'docs/',
        'README.md',
        'requirements.txt',
        'setup.py'
    ]
    
    # 제외할 패턴
    exclude_patterns = ['__pycache__', '*.pyc', '.git']
    
    # 실제 파일 수집
    actual_files = []
    for item in files_to_include:
        if Path(item).exists():
            if Path(item).is_dir():
                # 디렉토리에서 제외 패턴 필터링
                for file in Path(item).rglob('*'):
                    if not any(pattern in str(file) for pattern in exclude_patterns):
                        actual_files.append(str(file))
            else:
                actual_files.append(item)
    
    # 압축
    output_file = f"release_v{version}.zip"
    if manager.compress_files(actual_files, output_file):
        # 압축 파일 정보
        info = manager.get_file_info(output_file)
        return {
            "package": output_file,
            "size": info['size_readable'],
            "files_count": len(actual_files)
        }
    
    return None
```

### 6. 압축 해제 (extract_archive)

압축 파일을 지정된 위치에 해제합니다.

```python
# ZIP 파일 해제
manager.extract_archive(
    archive='/downloads/archive.zip',
    destination='/extracted/'
)

# 대상 디렉토리 자동 생성
manager.extract_archive('/backup.tar.gz')
# backup/ 디렉토리에 자동 해제

# 실제 사용 예제: 업데이트 패치 적용
def apply_update_patch(patch_file):
    manager = FileManager()
    temp_dir = '/tmp/patch_extract'
    
    # 1. 임시 디렉토리에 압축 해제
    if not manager.extract_archive(patch_file, temp_dir):
        return {"success": False, "error": "압축 해제 실패"}
    
    # 2. 패치 파일 확인
    patch_info_file = f"{temp_dir}/patch_info.json"
    if not Path(patch_info_file).exists():
        return {"success": False, "error": "패치 정보 없음"}
    
    # 3. 기존 파일 백업
    with open(patch_info_file) as f:
        patch_info = json.load(f)
    
    backup_files = []
    for file_to_update in patch_info['files']:
        if Path(file_to_update).exists():
            backup = manager.create_backup(file_to_update)
            backup_files.append(backup)
    
    # 4. 파일 업데이트
    try:
        for source_file in Path(temp_dir).glob('*'):
            if source_file.name != 'patch_info.json':
                target = patch_info['target_dir'] / source_file.name
                manager.copy_file(str(source_file), str(target), overwrite=True)
        
        return {
            "success": True,
            "updated_files": len(patch_info['files']),
            "backups": backup_files
        }
    
    except Exception as e:
        # 롤백
        for backup in backup_files:
            original = backup.replace('_backup', '')
            manager.copy_file(backup, original, overwrite=True)
        
        return {"success": False, "error": str(e)}
```

### 7. 파일 정보 조회 (get_file_info)

파일의 상세 메타데이터를 조회합니다.

```python
info = manager.get_file_info('/path/to/file.txt')

if info:
    print(f"파일명: {info['name']}")
    print(f"크기: {info['size_readable']}")  # 예: "2.5 MB"
    print(f"절대 경로: {info['path']}")
    print(f"수정일: {info['modified']}")
    print(f"생성일: {info['created']}")
    print(f"확장자: {info['extension']}")
    print(f"MD5: {info['md5']}")

# 실제 사용 예제: 파일 인벤토리 생성
def create_file_inventory(directory):
    manager = FileManager()
    inventory = []
    
    for file_path in Path(directory).rglob('*'):
        if file_path.is_file():
            info = manager.get_file_info(str(file_path))
            if info:
                inventory.append({
                    'path': info['path'],
                    'size': info['size'],
                    'modified': info['modified'],
                    'checksum': info['md5']
                })
    
    # 크기별 정렬
    inventory.sort(key=lambda x: x['size'], reverse=True)
    
    # 통계
    total_size = sum(f['size'] for f in inventory)
    
    return {
        'total_files': len(inventory),
        'total_size': manager._format_size(total_size),
        'largest_files': inventory[:10],
        'inventory': inventory
    }
```

### 8. 체크섬 계산 (calculate_checksum)

파일의 체크섬을 계산하여 무결성을 검증합니다.

```python
# MD5 체크섬
md5_hash = manager.calculate_checksum('/file.dat', 'md5')

# SHA256 체크섬 (더 안전)
sha256_hash = manager.calculate_checksum('/file.dat', 'sha256')

# SHA1 체크섬
sha1_hash = manager.calculate_checksum('/file.dat', 'sha1')

# 실제 사용 예제: 파일 무결성 검증
class FileIntegrityChecker:
    def __init__(self):
        self.manager = FileManager()
    
    def create_manifest(self, directory):
        """디렉토리의 체크섬 매니페스트 생성"""
        manifest = {}
        
        for file_path in Path(directory).rglob('*'):
            if file_path.is_file():
                relative_path = file_path.relative_to(directory)
                checksum = self.manager.calculate_checksum(
                    str(file_path), 'sha256'
                )
                manifest[str(relative_path)] = checksum
        
        # 매니페스트 저장
        manifest_file = f"{directory}/manifest.json"
        with open(manifest_file, 'w') as f:
            json.dump(manifest, f, indent=2)
        
        return manifest_file
    
    def verify_integrity(self, directory, manifest_file):
        """매니페스트를 사용한 무결성 검증"""
        with open(manifest_file) as f:
            manifest = json.load(f)
        
        corrupted_files = []
        missing_files = []
        
        for relative_path, expected_checksum in manifest.items():
            file_path = Path(directory) / relative_path
            
            if not file_path.exists():
                missing_files.append(str(relative_path))
            else:
                actual_checksum = self.manager.calculate_checksum(
                    str(file_path), 'sha256'
                )
                if actual_checksum != expected_checksum:
                    corrupted_files.append(str(relative_path))
        
        return {
            "valid": len(corrupted_files) == 0 and len(missing_files) == 0,
            "corrupted": corrupted_files,
            "missing": missing_files
        }
```

### 9. 파일 검색 (find_files)

패턴을 사용하여 파일을 검색합니다.

```python
# 특정 확장자 검색
python_files = manager.find_files(
    directory='/project',
    pattern='*.py',
    recursive=True  # 하위 디렉토리 포함
)

# 여러 패턴 검색
images = manager.find_files('/media', '*.{jpg,png,gif}')

# 비재귀적 검색 (현재 디렉토리만)
txt_files = manager.find_files('/docs', '*.txt', recursive=False)

# 실제 사용 예제: 중복 파일 찾기
def find_duplicate_files(directory):
    manager = FileManager()
    checksums = {}
    duplicates = []
    
    # 모든 파일의 체크섬 계산
    all_files = manager.find_files(directory, '*')
    
    for file_path in all_files:
        checksum = manager.calculate_checksum(file_path, 'md5')
        
        if checksum in checksums:
            duplicates.append({
                'original': checksums[checksum],
                'duplicate': file_path,
                'checksum': checksum
            })
        else:
            checksums[checksum] = file_path
    
    # 크기 정보 추가
    for dup in duplicates:
        info = manager.get_file_info(dup['duplicate'])
        dup['size'] = info['size_readable']
    
    return {
        'total_files': len(all_files),
        'unique_files': len(checksums),
        'duplicate_count': len(duplicates),
        'duplicates': duplicates,
        'space_wasted': sum(
            manager.get_file_info(d['duplicate'])['size'] 
            for d in duplicates
        )
    }
```

### 10. 디렉토리 동기화 (sync_directories)

두 디렉토리의 내용을 동기화합니다.

```python
# 단방향 동기화
manager.sync_directories(
    source='/master/data',
    destination='/backup/data',
    delete_extra=False  # 대상에만 있는 파일 유지
)

# 양방향 동기화 (미러링)
manager.sync_directories(
    source='/master/data',
    destination='/mirror/data',
    delete_extra=True  # 대상에만 있는 파일 삭제
)

# 실제 사용 예제: 프로젝트 동기화
class ProjectSync:
    def __init__(self):
        self.manager = FileManager()
    
    def sync_to_remote(self, local_dir, remote_dir):
        """로컬을 원격으로 동기화"""
        # 제외 패턴
        exclude_patterns = [
            '.git', '__pycache__', '*.pyc', 
            'node_modules', '.env', '*.log'
        ]
        
        # 동기화 전 백업
        backup = self.manager.create_backup(remote_dir)
        
        try:
            # 동기화 실행
            success = self.manager.sync_directories(
                source=local_dir,
                destination=remote_dir,
                delete_extra=True
            )
            
            if success:
                # 제외 패턴 파일 삭제
                for pattern in exclude_patterns:
                    for file in Path(remote_dir).rglob(pattern):
                        self.manager.delete_file(str(file))
                
                return {
                    "status": "success",
                    "backup": backup
                }
            
        except Exception as e:
            # 실패시 롤백
            if backup:
                self.manager.sync_directories(backup, remote_dir, True)
            
            return {
                "status": "failed",
                "error": str(e)
            }
    
    def two_way_sync(self, dir1, dir2):
        """양방향 동기화"""
        # 각 디렉토리의 최신 파일 확인
        files1 = set(Path(dir1).rglob('*'))
        files2 = set(Path(dir2).rglob('*'))
        
        # dir1 -> dir2 동기화 (더 최신 파일만)
        for file1 in files1:
            if file1.is_file():
                rel_path = file1.relative_to(dir1)
                file2 = Path(dir2) / rel_path
                
                if not file2.exists() or \
                   file1.stat().st_mtime > file2.stat().st_mtime:
                    file2.parent.mkdir(parents=True, exist_ok=True)
                    self.manager.copy_file(str(file1), str(file2), True)
        
        # dir2 -> dir1 동기화 (더 최신 파일만)
        for file2 in files2:
            if file2.is_file():
                rel_path = file2.relative_to(dir2)
                file1 = Path(dir1) / rel_path
                
                if not file1.exists() or \
                   file2.stat().st_mtime > file1.stat().st_mtime:
                    file1.parent.mkdir(parents=True, exist_ok=True)
                    self.manager.copy_file(str(file2), str(file1), True)
        
        return "양방향 동기화 완료"
```

## 실제 사용 예제

### 예제 1: 자동 백업 시스템

```python
from data_validator.fileutils import FileManager
from datetime import datetime, timedelta
import schedule
import time

class AutoBackupManager:
    def __init__(self, source_dirs, backup_root='/backups'):
        self.manager = FileManager(log_file='/var/log/backup.log')
        self.source_dirs = source_dirs
        self.backup_root = backup_root
    
    def daily_backup(self):
        """일일 백업 작업"""
        date_str = datetime.now().strftime('%Y%m%d')
        daily_dir = f"{self.backup_root}/daily/{date_str}"
        
        for source in self.source_dirs:
            # 백업 생성
            backup_path = self.manager.create_backup(
                source=source,
                backup_dir=daily_dir
            )
            
            if backup_path:
                # 압축
                zip_path = f"{backup_path}.zip"
                self.manager.compress_files(
                    files=[backup_path],
                    output=zip_path,
                    compression_level=9
                )
                
                # 원본 백업 삭제 (압축본만 유지)
                self.manager.delete_file(backup_path)
    
    def weekly_backup(self):
        """주간 전체 백업"""
        week_num = datetime.now().isocalendar()[1]
        weekly_dir = f"{self.backup_root}/weekly/week_{week_num}"
        
        # 모든 소스를 하나의 압축 파일로
        all_sources = []
        for source in self.source_dirs:
            all_sources.extend(self.manager.find_files(source, '*'))
        
        output_file = f"{weekly_dir}/full_backup.tar.gz"
        self.manager.compress_files(
            files=all_sources,
            output=output_file,
            format='tar.gz'
        )
    
    def cleanup_old_backups(self, retention_days=30):
        """오래된 백업 정리"""
        cutoff_date = datetime.now() - timedelta(days=retention_days)
        
        for backup_file in Path(self.backup_root).rglob('*'):
            if backup_file.is_file():
                file_date = datetime.fromtimestamp(
                    backup_file.stat().st_mtime
                )
                
                if file_date < cutoff_date:
                    self.manager.delete_file(str(backup_file))
    
    def verify_backups(self):
        """백업 무결성 검증"""
        results = []
        
        for backup_file in Path(self.backup_root).rglob('*.zip'):
            # 압축 파일 테스트
            try:
                import zipfile
                with zipfile.ZipFile(backup_file, 'r') as zf:
                    bad_file = zf.testzip()
                    
                    if bad_file:
                        results.append({
                            'file': str(backup_file),
                            'status': 'corrupted',
                            'error': f"Bad file: {bad_file}"
                        })
                    else:
                        results.append({
                            'file': str(backup_file),
                            'status': 'valid'
                        })
            except Exception as e:
                results.append({
                    'file': str(backup_file),
                    'status': 'error',
                    'error': str(e)
                })
        
        return results
    
    def run_scheduler(self):
        """스케줄러 실행"""
        # 스케줄 설정
        schedule.every().day.at("02:00").do(self.daily_backup)
        schedule.every().sunday.at("03:00").do(self.weekly_backup)
        schedule.every().day.at("04:00").do(
            self.cleanup_old_backups, retention_days=30
        )
        
        while True:
            schedule.run_pending()
            time.sleep(60)

# 사용 예
backup_manager = AutoBackupManager(
    source_dirs=['/var/www', '/etc', '/home/user/documents'],
    backup_root='/mnt/backup'
)

# 즉시 백업 실행
backup_manager.daily_backup()

# 스케줄러 시작 (데몬으로 실행)
# backup_manager.run_scheduler()
```

### 예제 2: 파일 배포 시스템

```python
from data_validator.fileutils import FileManager
import hashlib

class FileDistribution:
    def __init__(self):
        self.manager = FileManager()
    
    def prepare_distribution(self, source_dir, version):
        """배포 패키지 준비"""
        
        # 1. 임시 디렉토리 생성
        temp_dir = f"/tmp/dist_{version}"
        Path(temp_dir).mkdir(exist_ok=True)
        
        # 2. 필요한 파일만 복사
        include_patterns = ['*.py', '*.json', '*.md']
        exclude_patterns = ['test_*', '__pycache__']
        
        for pattern in include_patterns:
            files = self.manager.find_files(source_dir, pattern)
            for file in files:
                # 제외 패턴 체크
                if not any(exc in file for exc in exclude_patterns):
                    rel_path = Path(file).relative_to(source_dir)
                    dest = Path(temp_dir) / rel_path
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    self.manager.copy_file(file, str(dest))
        
        # 3. 버전 정보 파일 생성
        version_info = {
            'version': version,
            'build_date': datetime.now().isoformat(),
            'files': []
        }
        
        # 4. 체크섬 계산
        for file in Path(temp_dir).rglob('*'):
            if file.is_file():
                checksum = self.manager.calculate_checksum(
                    str(file), 'sha256'
                )
                version_info['files'].append({
                    'path': str(file.relative_to(temp_dir)),
                    'checksum': checksum,
                    'size': file.stat().st_size
                })
        
        # 버전 정보 저장
        with open(f"{temp_dir}/version.json", 'w') as f:
            json.dump(version_info, f, indent=2)
        
        # 5. 압축 패키지 생성
        package_name = f"release_v{version}.tar.gz"
        self.manager.compress_files(
            files=[temp_dir],
            output=package_name,
            format='tar.gz'
        )
        
        # 6. 임시 디렉토리 정리
        self.manager.delete_file(temp_dir)
        
        return {
            'package': package_name,
            'size': self.manager.get_file_info(package_name)['size_readable'],
            'checksum': self.manager.calculate_checksum(package_name, 'sha256')
        }
    
    def deploy_to_servers(self, package_file, servers):
        """여러 서버에 배포"""
        results = []
        
        for server in servers:
            try:
                # 1. 서버에 패키지 복사 (실제로는 SCP/SFTP 사용)
                remote_path = f"//{server}/deployments/{Path(package_file).name}"
                self.manager.copy_file(package_file, remote_path)
                
                # 2. 원격 서버에서 압축 해제
                extract_dir = f"//{server}/applications/current"
                self.manager.extract_archive(remote_path, extract_dir)
                
                # 3. 배포 확인
                version_file = f"{extract_dir}/version.json"
                if Path(version_file).exists():
                    results.append({
                        'server': server,
                        'status': 'success',
                        'deployed_to': extract_dir
                    })
                else:
                    results.append({
                        'server': server,
                        'status': 'failed',
                        'error': 'Version file not found'
                    })
                    
            except Exception as e:
                results.append({
                    'server': server,
                    'status': 'failed',
                    'error': str(e)
                })
        
        return results
```

### 예제 3: 로그 파일 관리

```python
from data_validator.fileutils import FileManager

class LogManager:
    def __init__(self, log_dir='/var/log'):
        self.manager = FileManager()
        self.log_dir = log_dir
    
    def rotate_logs(self, max_size_mb=100, keep_count=5):
        """로그 파일 로테이션"""
        log_files = self.manager.find_files(self.log_dir, '*.log', recursive=False)
        
        for log_file in log_files:
            info = self.manager.get_file_info(log_file)
            size_mb = info['size'] / (1024 * 1024)
            
            if size_mb > max_size_mb:
                # 기존 로테이션 파일 이동
                for i in range(keep_count - 1, 0, -1):
                    old_name = f"{log_file}.{i}"
                    new_name = f"{log_file}.{i + 1}"
                    
                    if Path(old_name).exists():
                        if i == keep_count - 1:
                            # 가장 오래된 파일 삭제
                            self.manager.delete_file(old_name)
                        else:
                            self.manager.move_file(old_name, new_name)
                
                # 현재 로그 파일 로테이션
                self.manager.move_file(log_file, f"{log_file}.1")
                
                # 새 로그 파일 생성
                Path(log_file).touch()
    
    def archive_old_logs(self, days_old=30):
        """오래된 로그 압축 보관"""
        cutoff_date = datetime.now() - timedelta(days=days_old)
        archive_dir = f"{self.log_dir}/archives"
        Path(archive_dir).mkdir(exist_ok=True)
        
        logs_to_archive = []
        
        for log_file in Path(self.log_dir).glob('*.log.*'):
            file_date = datetime.fromtimestamp(log_file.stat().st_mtime)
            
            if file_date < cutoff_date:
                logs_to_archive.append(str(log_file))
        
        if logs_to_archive:
            # 월별로 압축
            month_str = cutoff_date.strftime('%Y%m')
            archive_file = f"{archive_dir}/logs_{month_str}.tar.gz"
            
            self.manager.compress_files(
                files=logs_to_archive,
                output=archive_file,
                format='tar.gz',
                compression_level=9
            )
            
            # 압축된 파일 삭제
            for log_file in logs_to_archive:
                self.manager.delete_file(log_file)
            
            return f"{len(logs_to_archive)}개 로그 파일 압축 완료"
    
    def analyze_log_sizes(self):
        """로그 파일 크기 분석"""
        total_size = 0
        log_stats = []
        
        for log_file in Path(self.log_dir).rglob('*.log*'):
            if log_file.is_file():
                info = self.manager.get_file_info(str(log_file))
                total_size += info['size']
                
                log_stats.append({
                    'file': info['name'],
                    'size': info['size_readable'],
                    'modified': info['modified']
                })
        
        # 크기순 정렬
        log_stats.sort(key=lambda x: x['size'], reverse=True)
        
        return {
            'total_size': self.manager._format_size(total_size),
            'file_count': len(log_stats),
            'largest_files': log_stats[:10]
        }

# 사용 예
log_manager = LogManager('/var/log/myapp')

# 로그 로테이션
log_manager.rotate_logs(max_size_mb=100, keep_count=5)

# 오래된 로그 압축
result = log_manager.archive_old_logs(days_old=30)
print(result)

# 로그 크기 분석
stats = log_manager.analyze_log_sizes()
print(f"총 로그 크기: {stats['total_size']}")
```

## 성능 최적화

### 대용량 파일 처리

```python
class LargeFileHandler:
    def __init__(self):
        self.manager = FileManager()
        self.chunk_size = 1024 * 1024 * 10  # 10MB chunks
    
    def copy_large_file(self, source, destination, callback=None):
        """대용량 파일 복사 with 진행률"""
        source_size = Path(source).stat().st_size
        copied_size = 0
        
        with open(source, 'rb') as src:
            with open(destination, 'wb') as dst:
                while True:
                    chunk = src.read(self.chunk_size)
                    if not chunk:
                        break
                    
                    dst.write(chunk)
                    copied_size += len(chunk)
                    
                    if callback:
                        progress = (copied_size / source_size) * 100
                        callback(progress)
        
        # 메타데이터 복사
        shutil.copystat(source, destination)
        return True
    
    def calculate_checksum_chunked(self, file_path):
        """대용량 파일 체크섬 계산"""
        hash_sha256 = hashlib.sha256()
        
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(self.chunk_size), b''):
                hash_sha256.update(chunk)
        
        return hash_sha256.hexdigest()
```

### 병렬 처리

```python
from concurrent.futures import ThreadPoolExecutor, as_completed

class ParallelFileProcessor:
    def __init__(self, max_workers=4):
        self.manager = FileManager()
        self.max_workers = max_workers
    
    def parallel_copy(self, file_pairs):
        """여러 파일 병렬 복사"""
        results = []
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {
                executor.submit(
                    self.manager.copy_file, src, dst, True
                ): (src, dst)
                for src, dst in file_pairs
            }
            
            for future in as_completed(futures):
                src, dst = futures[future]
                try:
                    success = future.result()
                    results.append({
                        'source': src,
                        'destination': dst,
                        'status': 'success' if success else 'failed'
                    })
                except Exception as e:
                    results.append({
                        'source': src,
                        'destination': dst,
                        'status': 'error',
                        'error': str(e)
                    })
        
        return results
    
    def parallel_checksum(self, files):
        """여러 파일 체크섬 병렬 계산"""
        checksums = {}
        
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {
                executor.submit(
                    self.manager.calculate_checksum, file, 'sha256'
                ): file
                for file in files
            }
            
            for future in as_completed(futures):
                file = futures[future]
                try:
                    checksum = future.result()
                    checksums[file] = checksum
                except Exception as e:
                    checksums[file] = f"Error: {e}"
        
        return checksums
```

## 보안 고려사항

1. **안전 삭제**: `secure=True` 옵션으로 민감한 파일을 복구 불가능하게 삭제
2. **체크섬 검증**: 파일 전송 후 무결성 확인
3. **권한 보존**: 파일 복사시 원본 권한 유지
4. **로깅**: 모든 작업을 로그에 기록하여 감사 추적 가능

## 자주 묻는 질문

**Q: 네트워크 드라이브도 지원하나요?**
A: 운영체제에서 마운트된 네트워크 드라이브는 로컬 파일처럼 사용 가능합니다.

**Q: 심볼릭 링크는 어떻게 처리되나요?**
A: 기본적으로 심볼릭 링크가 가리키는 실제 파일을 복사합니다.

**Q: 파일 잠금 상황은 어떻게 처리하나요?**
A: 파일이 다른 프로세스에 의해 잠긴 경우 작업이 실패하고 로그에 기록됩니다.