#!/usr/bin/env python3
"""
Автоматический мониторинг Free Fire API Bot
Обнаружение необходимости обновления при смене версии игры
"""

import asyncio
import json
import time
import logging
import smtplib
import requests
from email.mime.text import MIMEText
from datetime import datetime, timedelta
from typing import Dict, List, Tuple

# Настройка логирования
logging.basicConfig(
    filename='ff_api_monitor.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class FFAPIMonitor:
    def __init__(self, api_url: str, test_uid: str = "123456789"):
        self.api_url = api_url
        self.test_uid = test_uid
        self.regions = ["IND", "BR", "US", "SAC", "NA", "SG", "RU", "ID", "TW", "VN", "TH", "ME", "PK", "CIS", "BD", "EUROPE"]
        self.error_threshold = 3  # Количество ошибок для триггера алерта
        self.consecutive_errors = {region: 0 for region in self.regions}
        self.last_success = {region: None for region in self.regions}
        
    async def test_region(self, region: str) -> Tuple[bool, str]:
        """Тестирование API для конкретного региона"""
        try:
            url = f"{self.api_url}/player-info?uid={self.test_uid}&region={region}"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                # Проверка на ошибки в ответе
                if "error" in data:
                    error_msg = data["error"]
                    if any(keyword in error_msg.lower() for keyword in [
                        "invalid", "authentication", "update required", "version"
                    ]):
                        return False, f"API Error: {error_msg}"
                
                # Проверка структуры ответа
                if not self.validate_response_structure(data):
                    return False, "Invalid response structure"
                
                return True, "Success"
            else:
                return False, f"HTTP {response.status_code}: {response.text}"
                
        except requests.exceptions.Timeout:
            return False, "Timeout"
        except requests.exceptions.RequestException as e:
            return False, f"Request error: {str(e)}"
        except json.JSONDecodeError:
            return False, "Invalid JSON response"
        except Exception as e:
            return False, f"Unexpected error: {str(e)}"
    
    def validate_response_structure(self, data: Dict) -> bool:
        """Проверка структуры ответа API"""
        # Базовые проверки структуры
        required_fields = ["player", "stats", "rank"]
        
        for field in required_fields:
            if field not in data:
                logging.warning(f"Missing required field: {field}")
                return False
        
        return True
    
    async def check_all_regions(self) -> Dict[str, Dict]:
        """Проверка всех регионов"""
        results = {}
        
        for region in self.regions:
            success, message = await self.test_region(region)
            results[region] = {
                "success": success,
                "message": message,
                "timestamp": datetime.now().isoformat()
            }
            
            # Обновление счетчиков ошибок
            if success:
                self.consecutive_errors[region] = 0
                self.last_success[region] = datetime.now()
            else:
                self.consecutive_errors[region] += 1
                
            logging.info(f"Region {region}: {'SUCCESS' if success else 'FAILED'} - {message}")
        
        return results
    
    def detect_update_needed(self, results: Dict[str, Dict]) -> bool:
        """Определение необходимости обновления"""
        failed_regions = 0
        critical_errors = 0
        
        for region, result in results.items():
            if not result["success"]:
                failed_regions += 1
                
                # Проверка на критические ошибки
                error_msg = result["message"].lower()
                if any(keyword in error_msg for keyword in [
                    "update required", "version", "authentication failed", "invalid uid"
                ]):
                    critical_errors += 1
        
        # Триггер обновления если:
        # 1. Больше 50% регионов не работают
        # 2. Есть критические ошибки в нескольких регионах
        # 3. Все регионы показывают ошибки аутентификации
        
        update_needed = (
            failed_regions > len(self.regions) * 0.5 or
            critical_errors >= 3 or
            all("authentication" in results[r]["message"].lower() for r in self.regions if not results[r]["success"])
        )
        
        if update_needed:
            logging.warning(f"UPDATE NEEDED: {failed_regions}/{len(self.regions)} regions failed, {critical_errors} critical errors")
        
        return update_needed
    
    def generate_report(self, results: Dict[str, Dict]) -> str:
        """Генерация отчета"""
        successful = sum(1 for r in results.values() if r["success"])
        failed = len(results) - successful
        
        report = f"""
Free Fire API Monitor Report
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Summary:
- Total Regions: {len(self.regions)}
- Successful: {successful}
- Failed: {failed}
- Success Rate: {(successful/len(self.regions)*100):.1f}%

Failed Regions:
"""
        
        for region, result in results.items():
            if not result["success"]:
                report += f"- {region}: {result['message']}\n"
        
        return report
    
    def send_alert(self, subject: str, message: str):
        """Отправка алерта (заглушка)"""
        # Здесь можно добавить отправку email, Slack, Telegram и т.д.
        logging.critical(f"ALERT - {subject}: {message}")
        print(f"🚨 ALERT: {subject}")
        print(message)
    
    async def run_monitoring_cycle(self):
        """Запуск цикла мониторинга"""
        logging.info("Starting monitoring cycle")
        
        try:
            results = await self.check_all_regions()
            
            # Проверка необходимости обновления
            if self.detect_update_needed(results):
                report = self.generate_report(results)
                self.send_alert(
                    "Free Fire API Update Required",
                    f"API may need update due to game version change.\n\n{report}"
                )
            
            # Отправка еженедельного отчета
            if datetime.now().weekday() == 0 and datetime.now().hour == 9:  # Понедельник 9:00
                report = self.generate_report(results)
                self.send_alert(
                    "Free Fire API Weekly Report",
                    report
                )
                
        except Exception as e:
            logging.error(f"Monitoring cycle failed: {str(e)}")
            self.send_alert("Monitoring Error", f"Monitoring cycle failed: {str(e)}")

async def main():
    """Основная функция"""
    # Настройки
    API_URL = "http://localhost:5000"  # Замените на ваш URL
    
    monitor = FFAPIMonitor(API_URL)
    
    print("🔍 Starting Free Fire API Monitor")
    print(f"📡 Monitoring API: {API_URL}")
    print("⏰ Running continuous monitoring...")
    
    while True:
        await monitor.run_monitoring_cycle()
        
        # Ждем 6 часов до следующей проверки
        await asyncio.sleep(6 * 60 * 60)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n🛑 Monitoring stopped by user")
    except Exception as e:
        print(f"❌ Fatal error: {str(e)}")
        logging.critical(f"Fatal error: {str(e)}")
