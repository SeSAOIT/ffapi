#!/usr/bin/env python3
"""
Скрипт для автоматического обновления Free Fire API Bot
При смене версии игры
"""

import os
import sys
import json
import shutil
import subprocess
from datetime import datetime
from typing import Dict, List

class FFAPIUpdater:
    def __init__(self):
        self.backup_dir = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        self.config_file = "update_config.json"
        
    def create_backup(self):
        """Создание резервной копии"""
        print("📦 Creating backup...")
        
        if not os.path.exists(self.backup_dir):
            os.makedirs(self.backup_dir)
        
        # Копирование основных файлов
        files_to_backup = [
            "app.py", "requirements.txt", "vercel.json",
            "index.py", "wsgi.py", "Procfile", "runtime.txt"
        ]
        
        for file in files_to_backup:
            if os.path.exists(file):
                shutil.copy2(file, self.backup_dir)
        
        # Копирование proto директории
        if os.path.exists("proto"):
            shutil.copytree("proto", os.path.join(self.backup_dir, "proto"))
        
        print(f"✅ Backup created: {self.backup_dir}")
    
    def update_release_version(self, new_version: str):
        """Обновление версии релиза"""
        print(f"🔄 Updating release version to: {new_version}")
        
        with open("app.py", "r", encoding="utf-8") as f:
            content = f.read()
        
        # Замена версии
        import re
        content = re.sub(
            r'RELEASEVERSION = "OB\d+"',
            f'RELEASEVERSION = "{new_version}"',
            content
        )
        
        with open("app.py", "w", encoding="utf-8") as f:
            f.write(content)
        
        print(f"✅ Release version updated to {new_version}")
    
    def update_encryption_keys(self, new_key: str = None, new_iv: str = None):
        """Обновление ключей шифрования"""
        if new_key and new_iv:
            print("🔐 Updating encryption keys...")
            
            with open("app.py", "r", encoding="utf-8") as f:
                content = f.read()
            
            # Замена ключей
            import re
            content = re.sub(
                r'MAIN_KEY = base64\.b64decode\(\'[^\']+\'\)',
                f'MAIN_KEY = base64.b64decode(\'{new_key}\')',
                content
            )
            content = re.sub(
                r'MAIN_IV = base64\.b64decode\(\'[^\']+\'\)',
                f'MAIN_IV = base64.b64decode(\'{new_iv}\')',
                content
            )
            
            with open("app.py", "w", encoding="utf-8") as f:
                f.write(content)
            
            print("✅ Encryption keys updated")
        else:
            print("⚠️ Skipping encryption keys update (not provided)")
    
    def update_user_agent(self, new_user_agent: str = None):
        """Обновление User-Agent"""
        if new_user_agent:
            print("📱 Updating User-Agent...")
            
            with open("app.py", "r", encoding="utf-8") as f:
                content = f.read()
            
            import re
            content = re.sub(
                r'USERAGENT = "[^"]+"',
                f'USERAGENT = "{new_user_agent}"',
                content
            )
            
            with open("app.py", "w", encoding="utf-8") as f:
                f.write(content)
            
            print("✅ User-Agent updated")
        else:
            print("⚠️ Skipping User-Agent update (not provided)")
    
    def update_proto_files(self, proto_dir: str = None):
        """Обновление Protocol Buffer файлов"""
        if proto_dir and os.path.exists(proto_dir):
            print("📄 Updating Protocol Buffer files...")
            
            # Удаление старых proto файлов
            if os.path.exists("proto"):
                shutil.rmtree("proto")
            
            # Копирование новых
            shutil.copytree(proto_dir, "proto")
            
            print("✅ Protocol Buffer files updated")
        else:
            print("⚠️ Skipping Protocol Buffer update (directory not provided)")
    
    def update_account_credentials(self, new_credentials: Dict[str, str] = None):
        """Обновление учетных данных"""
        if new_credentials:
            print("👤 Updating account credentials...")
            
            with open("app.py", "r", encoding="utf-8") as f:
                content = f.read()
            
            # Замена учетных данных
            for region, credentials in new_credentials.items():
                import re
                pattern = rf'elif r in \{{"[^"]+"\}}:[\s\S]*?return "[^"]+"'
                replacement = f'elif r in {{"{region}"}}:\n        return "{credentials}"'
                content = re.sub(pattern, replacement, content)
            
            with open("app.py", "w", encoding="utf-8") as f:
                f.write(content)
            
            print("✅ Account credentials updated")
        else:
            print("⚠️ Skipping account credentials update (not provided)")
    
    def test_api(self):
        """Тестирование обновленного API"""
        print("🧪 Testing updated API...")
        
        try:
            # Запуск тестового сервера
            import subprocess
            import time
            
            # Запуск сервера в фоне
            process = subprocess.Popen([sys.executable, "app.py"], 
                                     stdout=subprocess.PIPE, 
                                     stderr=subprocess.PIPE)
            
            # Ждем запуска
            time.sleep(5)
            
            # Тест API
            import requests
            try:
                response = requests.get(
                    "http://localhost:5000/player-info?uid=123456789&region=IND",
                    timeout=10
                )
                
                if response.status_code == 200:
                    data = response.json()
                    if "error" not in data:
                        print("✅ API test successful")
                        return True
                    else:
                        print(f"❌ API returned error: {data['error']}")
                        return False
                else:
                    print(f"❌ API test failed: HTTP {response.status_code}")
                    return False
                    
            except Exception as e:
                print(f"❌ API test failed: {str(e)}")
                return False
            finally:
                # Остановка сервера
                process.terminate()
                process.wait()
                
        except Exception as e:
            print(f"❌ Testing failed: {str(e)}")
            return False
    
    def rollback(self):
        """Откат к предыдущей версии"""
        print("🔄 Rolling back to previous version...")
        
        if os.path.exists(self.backup_dir):
            # Восстановление файлов
            for file in os.listdir(self.backup_dir):
                src = os.path.join(self.backup_dir, file)
                if os.path.isfile(src):
                    shutil.copy2(src, file)
                elif os.path.isdir(src):
                    if os.path.exists(file):
                        shutil.rmtree(file)
                    shutil.copytree(src, file)
            
            print("✅ Rollback completed")
        else:
            print("❌ Backup directory not found")
    
    def run_update(self, config: Dict):
        """Запуск процесса обновления"""
        print("🚀 Starting Free Fire API update process...")
        
        try:
            # 1. Создание резервной копии
            self.create_backup()
            
            # 2. Обновление версии
            if "release_version" in config:
                self.update_release_version(config["release_version"])
            
            # 3. Обновление ключей шифрования
            if "encryption_keys" in config:
                keys = config["encryption_keys"]
                self.update_encryption_keys(keys.get("key"), keys.get("iv"))
            
            # 4. Обновление User-Agent
            if "user_agent" in config:
                self.update_user_agent(config["user_agent"])
            
            # 5. Обновление proto файлов
            if "proto_directory" in config:
                self.update_proto_files(config["proto_directory"])
            
            # 6. Обновление учетных данных
            if "account_credentials" in config:
                self.update_account_credentials(config["account_credentials"])
            
            # 7. Тестирование
            if self.test_api():
                print("🎉 Update completed successfully!")
                return True
            else:
                print("❌ Update failed - rolling back...")
                self.rollback()
                return False
                
        except Exception as e:
            print(f"❌ Update failed: {str(e)}")
            print("🔄 Rolling back...")
            self.rollback()
            return False

def main():
    """Основная функция"""
    updater = FFAPIUpdater()
    
    # Пример конфигурации обновления
    config = {
        "release_version": "OB49",
        "encryption_keys": {
            "key": "новый_ключ_base64",
            "iv": "новый_iv_base64"
        },
        "user_agent": "Dalvik/2.1.0 (Linux; U; Android 14; CPH2095 Build/RKQ1.211119.002)",
        "proto_directory": "new_proto_files",
        "account_credentials": {
            "IND": "uid=1234567890&password=новый_пароль",
            "BR": "uid=0987654321&password=новый_пароль"
        }
    }
    
    # Загрузка конфигурации из файла
    if os.path.exists("update_config.json"):
        with open("update_config.json", "r") as f:
            config = json.load(f)
    
    # Запуск обновления
    success = updater.run_update(config)
    
    if success:
        print("✅ Update process completed successfully!")
        sys.exit(0)
    else:
        print("❌ Update process failed!")
        sys.exit(1)

if __name__ == "__main__":
    main()
