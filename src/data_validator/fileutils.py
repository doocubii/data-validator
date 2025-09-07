"""
FileUtils - 파일 관리 유틸리티
파일 복사, 이동, 압축, 백업 기능을 제공합니다.
"""

import os
import shutil
import zipfile
import tarfile
import hashlib
import json
import logging
from pathlib import Path
from typing import List, Optional, Dict, Any, Union
from datetime import datetime


class FileManager:
    """파일 관리를 위한 메인 클래스"""
    
    def __init__(self, log_file: Optional[str] = None):
        """
        Args:
            log_file: 로그 파일 경로 (선택사항)
        """
        self.setup_logging(log_file)
        
    def setup_logging(self, log_file: Optional[str] = None):
        """로깅 설정"""
        log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        
        if log_file:
            logging.basicConfig(
                level=logging.INFO,
                format=log_format,
                handlers=[
                    logging.FileHandler(log_file),
                    logging.StreamHandler()
                ]
            )
        else:
            logging.basicConfig(level=logging.INFO, format=log_format)
        
        self.logger = logging.getLogger(__name__)
    
    def copy_file(self, source: str, destination: str, 
                  overwrite: bool = False) -> bool:
        """
        파일 복사
        
        Args:
            source: 원본 파일 경로
            destination: 대상 경로
            overwrite: 덮어쓰기 여부
            
        Returns:
            성공 여부
        """
        try:
            source_path = Path(source)
            dest_path = Path(destination)
            
            if not source_path.exists():
                self.logger.error(f"Source file not found: {source}")
                return False
            
            if dest_path.exists() and not overwrite:
                self.logger.warning(f"Destination exists and overwrite is False: {destination}")
                return False
            
            # 대상이 디렉토리인 경우
            if dest_path.is_dir():
                dest_path = dest_path / source_path.name
            
            shutil.copy2(source, dest_path)
            self.logger.info(f"File copied: {source} -> {dest_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error copying file: {e}")
            return False
    
    def move_file(self, source: str, destination: str,
                  overwrite: bool = False) -> bool:
        """
        파일 이동
        
        Args:
            source: 원본 파일 경로
            destination: 대상 경로
            overwrite: 덮어쓰기 여부
            
        Returns:
            성공 여부
        """
        try:
            source_path = Path(source)
            dest_path = Path(destination)
            
            if not source_path.exists():
                self.logger.error(f"Source file not found: {source}")
                return False
            
            if dest_path.exists() and not overwrite:
                self.logger.warning(f"Destination exists and overwrite is False: {destination}")
                return False
            
            # 대상이 디렉토리인 경우
            if dest_path.is_dir():
                dest_path = dest_path / source_path.name
            
            shutil.move(str(source_path), str(dest_path))
            self.logger.info(f"File moved: {source} -> {dest_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error moving file: {e}")
            return False
    
    def delete_file(self, file_path: str, secure: bool = False) -> bool:
        """
        파일 삭제
        
        Args:
            file_path: 삭제할 파일 경로
            secure: 안전 삭제 여부 (덮어쓰기 후 삭제)
            
        Returns:
            성공 여부
        """
        try:
            path = Path(file_path)
            
            if not path.exists():
                self.logger.warning(f"File not found: {file_path}")
                return False
            
            if secure and path.is_file():
                # 파일을 랜덤 데이터로 덮어쓰기
                file_size = path.stat().st_size
                with open(path, 'wb') as f:
                    f.write(os.urandom(file_size))
            
            if path.is_file():
                path.unlink()
            elif path.is_dir():
                shutil.rmtree(path)
            
            self.logger.info(f"File deleted: {file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error deleting file: {e}")
            return False
    
    def create_backup(self, source: str, backup_dir: str = None,
                     timestamp: bool = True) -> Optional[str]:
        """
        파일/디렉토리 백업 생성
        
        Args:
            source: 백업할 파일/디렉토리
            backup_dir: 백업 저장 디렉토리
            timestamp: 타임스탬프 추가 여부
            
        Returns:
            백업 파일 경로 또는 None
        """
        try:
            source_path = Path(source)
            
            if not source_path.exists():
                self.logger.error(f"Source not found: {source}")
                return None
            
            # 백업 디렉토리 설정
            if backup_dir:
                backup_path = Path(backup_dir)
            else:
                backup_path = source_path.parent / 'backups'
            
            backup_path.mkdir(parents=True, exist_ok=True)
            
            # 백업 파일명 생성
            if timestamp:
                timestamp_str = datetime.now().strftime('%Y%m%d_%H%M%S')
                backup_name = f"{source_path.stem}_{timestamp_str}{source_path.suffix}"
            else:
                backup_name = f"{source_path.stem}_backup{source_path.suffix}"
            
            backup_file = backup_path / backup_name
            
            if source_path.is_file():
                shutil.copy2(source, backup_file)
            else:
                shutil.copytree(source, backup_file)
            
            self.logger.info(f"Backup created: {backup_file}")
            return str(backup_file)
            
        except Exception as e:
            self.logger.error(f"Error creating backup: {e}")
            return None
    
    def compress_files(self, files: List[str], output: str,
                      format: str = 'zip', compression_level: int = 6) -> bool:
        """
        파일 압축
        
        Args:
            files: 압축할 파일 목록
            output: 출력 파일 경로
            format: 압축 형식 ('zip', 'tar', 'tar.gz')
            compression_level: 압축 레벨 (0-9)
            
        Returns:
            성공 여부
        """
        try:
            output_path = Path(output)
            
            if format == 'zip':
                with zipfile.ZipFile(output_path, 'w', 
                                   compression=zipfile.ZIP_DEFLATED,
                                   compresslevel=compression_level) as zipf:
                    for file in files:
                        file_path = Path(file)
                        if file_path.exists():
                            if file_path.is_file():
                                zipf.write(file, file_path.name)
                            else:
                                for root, dirs, filenames in os.walk(file):
                                    for filename in filenames:
                                        filepath = os.path.join(root, filename)
                                        arcname = os.path.relpath(filepath, file_path.parent)
                                        zipf.write(filepath, arcname)
            
            elif format in ['tar', 'tar.gz']:
                mode = 'w:gz' if format == 'tar.gz' else 'w'
                with tarfile.open(output_path, mode) as tar:
                    for file in files:
                        if Path(file).exists():
                            tar.add(file, arcname=Path(file).name)
            
            else:
                self.logger.error(f"Unsupported format: {format}")
                return False
            
            self.logger.info(f"Files compressed to: {output}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error compressing files: {e}")
            return False
    
    def extract_archive(self, archive: str, destination: str = None) -> bool:
        """
        압축 파일 해제
        
        Args:
            archive: 압축 파일 경로
            destination: 해제할 디렉토리
            
        Returns:
            성공 여부
        """
        try:
            archive_path = Path(archive)
            
            if not archive_path.exists():
                self.logger.error(f"Archive not found: {archive}")
                return False
            
            if destination:
                dest_path = Path(destination)
            else:
                dest_path = archive_path.parent / archive_path.stem
            
            dest_path.mkdir(parents=True, exist_ok=True)
            
            if archive.endswith('.zip'):
                with zipfile.ZipFile(archive, 'r') as zipf:
                    zipf.extractall(dest_path)
            
            elif archive.endswith(('.tar', '.tar.gz', '.tgz')):
                with tarfile.open(archive, 'r:*') as tar:
                    tar.extractall(dest_path)
            
            else:
                self.logger.error(f"Unsupported archive format: {archive}")
                return False
            
            self.logger.info(f"Archive extracted to: {dest_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error extracting archive: {e}")
            return False
    
    def get_file_info(self, file_path: str) -> Optional[Dict[str, Any]]:
        """
        파일 정보 조회
        
        Args:
            file_path: 파일 경로
            
        Returns:
            파일 정보 딕셔너리
        """
        try:
            path = Path(file_path)
            
            if not path.exists():
                return None
            
            stat = path.stat()
            
            info = {
                'name': path.name,
                'path': str(path.absolute()),
                'size': stat.st_size,
                'size_readable': self._format_size(stat.st_size),
                'is_file': path.is_file(),
                'is_dir': path.is_dir(),
                'created': datetime.fromtimestamp(stat.st_ctime).isoformat(),
                'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
                'accessed': datetime.fromtimestamp(stat.st_atime).isoformat(),
            }
            
            if path.is_file():
                info['extension'] = path.suffix
                info['md5'] = self.calculate_checksum(file_path, 'md5')
            
            return info
            
        except Exception as e:
            self.logger.error(f"Error getting file info: {e}")
            return None
    
    def calculate_checksum(self, file_path: str, algorithm: str = 'md5') -> Optional[str]:
        """
        파일 체크섬 계산
        
        Args:
            file_path: 파일 경로
            algorithm: 해시 알고리즘 ('md5', 'sha1', 'sha256')
            
        Returns:
            체크섬 문자열
        """
        try:
            path = Path(file_path)
            
            if not path.is_file():
                return None
            
            hash_func = {
                'md5': hashlib.md5,
                'sha1': hashlib.sha1,
                'sha256': hashlib.sha256
            }.get(algorithm, hashlib.md5)()
            
            with open(path, 'rb') as f:
                while chunk := f.read(8192):
                    hash_func.update(chunk)
            
            return hash_func.hexdigest()
            
        except Exception as e:
            self.logger.error(f"Error calculating checksum: {e}")
            return None
    
    def find_files(self, directory: str, pattern: str = '*',
                  recursive: bool = True) -> List[str]:
        """
        파일 검색
        
        Args:
            directory: 검색할 디렉토리
            pattern: 파일 패턴 (glob 패턴)
            recursive: 하위 디렉토리 검색 여부
            
        Returns:
            파일 경로 리스트
        """
        try:
            dir_path = Path(directory)
            
            if not dir_path.is_dir():
                self.logger.error(f"Directory not found: {directory}")
                return []
            
            if recursive:
                files = list(dir_path.rglob(pattern))
            else:
                files = list(dir_path.glob(pattern))
            
            return [str(f) for f in files if f.is_file()]
            
        except Exception as e:
            self.logger.error(f"Error finding files: {e}")
            return []
    
    def sync_directories(self, source: str, destination: str,
                        delete_extra: bool = False) -> bool:
        """
        디렉토리 동기화
        
        Args:
            source: 원본 디렉토리
            destination: 대상 디렉토리
            delete_extra: 대상에만 있는 파일 삭제 여부
            
        Returns:
            성공 여부
        """
        try:
            source_path = Path(source)
            dest_path = Path(destination)
            
            if not source_path.is_dir():
                self.logger.error(f"Source directory not found: {source}")
                return False
            
            dest_path.mkdir(parents=True, exist_ok=True)
            
            # 원본 파일 복사/업데이트
            for src_file in source_path.rglob('*'):
                if src_file.is_file():
                    rel_path = src_file.relative_to(source_path)
                    dst_file = dest_path / rel_path
                    
                    dst_file.parent.mkdir(parents=True, exist_ok=True)
                    
                    # 파일이 없거나 수정된 경우 복사
                    if not dst_file.exists() or \
                       src_file.stat().st_mtime > dst_file.stat().st_mtime:
                        shutil.copy2(src_file, dst_file)
                        self.logger.info(f"Synced: {rel_path}")
            
            # 대상에만 있는 파일 삭제
            if delete_extra:
                for dst_file in dest_path.rglob('*'):
                    if dst_file.is_file():
                        rel_path = dst_file.relative_to(dest_path)
                        src_file = source_path / rel_path
                        
                        if not src_file.exists():
                            dst_file.unlink()
                            self.logger.info(f"Deleted extra file: {rel_path}")
            
            self.logger.info(f"Directories synced: {source} -> {destination}")
            return True
            
        except Exception as e:
            self.logger.error(f"Error syncing directories: {e}")
            return False
    
    def _format_size(self, size: int) -> str:
        """파일 크기를 읽기 쉬운 형식으로 변환"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size < 1024.0:
                return f"{size:.2f} {unit}"
            size /= 1024.0
        return f"{size:.2f} PB"