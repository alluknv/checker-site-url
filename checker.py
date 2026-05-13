"""Основная логика проверки URL с поддержкой различных протоколов и редиректов"""
import re
import whois
import tldextract
from datetime import datetime
from urllib.parse import urlparse
from difflib import SequenceMatcher
import httpx
from bs4 import BeautifulSoup

# База данных брендов (упрощенная версия)
BRANDS_DATABASE = {
    "google.com": {
        "name": "Google",
        "category": "tech",
        "valid_domains": ["google.com", "google.ru", "youtube.com", "gmail.com"],
        "warning_keywords": ["login", "signin", "verify", "secure", "account"],
        "logo": "🔍"
    },
    "sberbank.ru": {
        "name": "Сбербанк",
        "category": "banking",
        "valid_domains": ["sberbank.ru", "sber.ru"],
        "warning_keywords": ["online", "auth", "payment", "confirm"],
        "logo": "🏦"
    },
    "apple.com": {
        "name": "Apple",
        "category": "tech",
        "valid_domains": ["apple.com", "icloud.com"],
        "warning_keywords": ["appleid", "verify", "secure", "account"],
        "logo": "🍎"
    },
    "microsoft.com": {
        "name": "Microsoft",
        "category": "tech",
        "valid_domains": ["microsoft.com", "live.com", "outlook.com"],
        "warning_keywords": ["login", "verify", "account", "secure"],
        "logo": "🪟"
    },
    "facebook.com": {
        "name": "Facebook",
        "category": "social",
        "valid_domains": ["facebook.com", "fb.com", "instagram.com"],
        "warning_keywords": ["login", "verify", "secure", "account"],
        "logo": "📘"
    },
    "yandex.ru": {
        "name": "Яндекс",
        "category": "tech",
        "valid_domains": ["yandex.ru", "ya.ru"],
        "warning_keywords": ["passport", "login", "verify", "secure"],
        "logo": "🧭"
    },
    "vk.com": {
        "name": "VK",
        "category": "social",
        "valid_domains": ["vk.com", "vkontakte.ru"],
        "warning_keywords": ["login", "verify", "secure"],
        "logo": "💙"
    },
    "mail.ru": {
        "name": "Mail.ru",
        "category": "email",
        "valid_domains": ["mail.ru", "bk.ru", "inbox.ru", "list.ru"],
        "warning_keywords": ["login", "verify", "secure"],
        "logo": "📧"
    },
    "gosuslugi.ru": {
        "name": "Госуслуги",
        "category": "government",
        "valid_domains": ["gosuslugi.ru", "esia.gosuslugi.ru"],
        "warning_keywords": ["login", "auth", "confirm"],
        "logo": "🏛️"
    },
    "tbank.ru": {
        "name": "Т-Банк",
        "category": "banking",
        "valid_domains": ["tbank.ru", "tinkoff.ru"],
        "warning_keywords": ["login", "auth", "payment"],
        "logo": "💳"
    },
    "ozon.ru": {
        "name": "Ozon",
        "category": "ecommerce",
        "valid_domains": ["ozon.ru", "ozon.by", "ozon.kz"],
        "warning_keywords": ["login", "auth", "payment", "confirm"],
        "logo": "📦"
    },
    "wildberries.ru": {
        "name": "Wildberries",
        "category": "ecommerce",
        "valid_domains": ["wildberries.ru", "wildberries.by", "wildberries.kz"],
        "warning_keywords": ["login", "auth", "payment"],
        "logo": "🛍️"
    },
    "paypal.com": {
        "name": "PayPal",
        "category": "payment",
        "valid_domains": ["paypal.com", "paypal.me"],
        "warning_keywords": ["login", "verify", "secure", "account"],
        "logo": "💸"
    }
}

SUSPICIOUS_KEYWORDS = [
    'login', 'signin', 'sign-in', 'log-in',
    'verify', 'verification', 'validate',
    'secure', 'security', 'safety',
    'account', 'accounts', 'myaccount',
    'update', 'upgrade', 'renew',
    'confirm', 'confirmation',
    'authenticate', 'authentication', 'auth',
    'restore', 'recover', 'recovery', 'reset',
    'unlock', 'unblock',
    'warning', 'alert', 'important',
    'suspended', 'limited', 'blocked',
    'payment', 'billing', 'invoice', 'transaction',
    'wallet', 'balance', 'deposit', 'withdraw',
    'gift', 'bonus', 'reward', 'prize', 'lottery',
    'free', 'offer', 'deal'
]

# Пороги уровней угрозы
THRESHOLDS = {
    "safe_max": 20,           # 0-20% → безопасно
    "suspicious_min": 21,     # 21-50% → средний уровень
    "suspicious_max": 50,
    "dangerous_min": 51       # 51-100% → опасно
}


class URLChecker:
    def __init__(self):
        self.brands_db = BRANDS_DATABASE
    
    def _get_redirect_status_text(self, status_code: int) -> str:
        """Возвращает текстовое описание кода редиректа"""
        status_texts = {
            301: "Moved Permanently (постоянный)",
            302: "Found (временный)",
            303: "See Other (смотри другое)",
            307: "Temporary Redirect (временный)",
            308: "Permanent Redirect (постоянный)"
        }
        return status_texts.get(status_code, f"Редирект {status_code}")
    
    def is_typo_squatting(self, domain: str, brand_domain: str, threshold: float = 0.85) -> bool:
        """Проверка на опечатку (typosquatting)"""
        similarity = SequenceMatcher(None, domain, brand_domain).ratio()
        return similarity > threshold and domain != brand_domain
    
    async def check_redirects(self, url: str, max_redirects: int = 10) -> dict:
        """Проверка цепочки редиректов"""
        result = {
            "redirects": [],
            "count": 0,
            "final_url": url,
            "is_suspicious": False,
            "warnings": [],
            "risk_increase": 0,
            "is_shortener": False
        }
        
        # Список известных сокращателей ссылок
        url_shorteners = [
            "bit.ly", "goo.gl", "tinyurl.com", "ow.ly", "is.gd", "cli.gs",
            "short.link", "cutt.ly", "rebrand.ly", "t.co", "buff.ly",
            "adf.ly", "shorte.st", "bc.vc", "v.gd", "pretty.link",
            "clck.ru", "u.to", "gg.gg", "soo.gd", "shorturl.at",
            "rb.gy", "short.gy", "1url.com", "2.gp", "7.ly",
            "click.ru", "vk.cc", "ok.to"
        ]
        
        # Проверяем, является ли исходная ссылка сокращателем
        domain = urlparse(url).netloc.lower()
        for shortener in url_shorteners:
            if shortener in domain:
                result["is_shortener"] = True
                result["warnings"].append(f"⚠️ Ссылка использует сокращатель ({shortener})")
                result["risk_increase"] = 25  # +25% за использование сокращателя
                result["is_suspicious"] = True
                break
        
        try:
            async with httpx.AsyncClient(follow_redirects=False, timeout=15.0) as client:
                current_url = url
                redirect_chain = []
                
                for i in range(max_redirects):
                    try:
                        response = await client.get(current_url, follow_redirects=False)
                        
                        # Проверяем статус код редиректа (3xx)
                        if response.status_code in [301, 302, 303, 307, 308]:
                            location = response.headers.get("location")
                            if location:
                                # Обрабатываем относительные редиректы
                                if location.startswith("/"):
                                    parsed = urlparse(current_url)
                                    location = f"{parsed.scheme}://{parsed.netloc}{location}"
                                elif not location.startswith(("http://", "https://")):
                                    parsed = urlparse(current_url)
                                    location = f"{parsed.scheme}://{parsed.netloc}/{location}"
                                
                                redirect_chain.append({
                                    "from": current_url,
                                    "to": location,
                                    "status_code": response.status_code,
                                    "status_text": self._get_redirect_status_text(response.status_code)
                                })
                                current_url = location
                            else:
                                break
                        else:
                            # Не редирект, выходим
                            break
                            
                    except httpx.TimeoutException:
                        result["warnings"].append(f"⚠️ Таймаут при проверке: {current_url}")
                        break
                    except Exception:
                        break
                
                result["redirects"] = redirect_chain
                result["count"] = len(redirect_chain)
                result["final_url"] = current_url if redirect_chain else url
                
                # Анализ подозрительных редиректов
                if result["count"] > 0:
                    result["warnings"].append(f"⚠️ Обнаружена переадресация ({result['count']} переходов)")
                    result["risk_increase"] += 10
                    result["is_suspicious"] = True
                    
                    # Дополнительная проверка сокращателей в цепочке
                    for redirect in redirect_chain:
                        from_domain = urlparse(redirect["from"]).netloc.lower()
                        for shortener in url_shorteners:
                            if shortener in from_domain:
                                result["warnings"].append(
                                    f"🚨 В цепочке перехода использован сокращатель ({shortener})"
                                )
                                result["risk_increase"] += 15
                                break
                    
                    # Слишком длинная цепочка
                    if result["count"] >= 5:
                        result["warnings"].append("⚠️ Очень длинная цепочка переадресаций")
                        result["risk_increase"] += 20
                    
                    # Смена протокола HTTPS → HTTP
                    original_protocol = urlparse(url).scheme
                    final_protocol = urlparse(result["final_url"]).scheme
                    if original_protocol == "https" and final_protocol == "http":
                        result["warnings"].append("🚨 Переадресация с HTTPS на HTTP - потеря шифрования!")
                        result["risk_increase"] += 30
                    
        except Exception:
            result["warnings"].append("⚠️ Ошибка при проверке редиректов")
            result["risk_increase"] = 10
        
        return result
    
    async def check_ssl_and_protocol(self, url: str, protocol: str, domain: str) -> dict:
        """Проверка безопасности протокола и SSL сертификата"""
        result = {
            "ssl_valid": False,
            "certificate_info": None,
            "warnings": [],
            "risk_increase": 0,
            "is_http": False
        }
        
        # Проверка протокола
        if protocol == "http":
            result["is_http"] = True
            result["warnings"].append("⚠️ Используется НЕЗАЩИЩЕННОЕ соединение (HTTP)")
            result["risk_increase"] = 35  # +35% за HTTP (средний уровень)
        elif protocol == "https":
            # Проверяем валидность SSL
            try:
                async with httpx.AsyncClient(timeout=5.0, verify=True) as client:
                    await client.get(f"https://{domain}")
                    result["ssl_valid"] = True
                    result["certificate_info"] = "SSL/TLS сертификат валиден"
            except httpx.ConnectError:
                result["ssl_valid"] = False
                result["certificate_info"] = "Не удалось подключиться по HTTPS"
                result["warnings"].append("⚠️ Не удалось установить HTTPS соединение")
                result["risk_increase"] = 15
            except httpx.SSLError:
                result["ssl_valid"] = False
                result["certificate_info"] = "SSL сертификат недействителен"
                result["warnings"].append("⚠️ SSL сертификат недействителен!")
                result["risk_increase"] = 25
            except Exception:
                result["ssl_valid"] = False
                result["certificate_info"] = "Ошибка проверки SSL"
                result["warnings"].append("⚠️ Ошибка при проверке SSL сертификата")
                result["risk_increase"] = 15
        else:
            result["warnings"].append(f"⚠️ Используется неизвестный протокол: {protocol}")
            result["risk_increase"] = 10
        
        return result
    
    async def check_domain_age(self, domain: str) -> dict:
        """Проверка возраста домена через WHOIS"""
        try:
            w = whois.whois(domain)
            if w.creation_date:
                creation_date = w.creation_date
                if isinstance(creation_date, list):
                    creation_date = creation_date[0]
                
                age = datetime.now() - creation_date
                age_days = age.days
                
                if age_days < 7:
                    return {"age_days": age_days, "is_suspicious": True,
                            "message": f"⚠️ Домену всего {age_days} дней (очень свежий!)", "risk_increase": 30}
                elif age_days < 30:
                    return {"age_days": age_days, "is_suspicious": True,
                            "message": f"⚠️ Домену {age_days} дней (свежий домен)", "risk_increase": 20}
                else:
                    return {"age_days": age_days, "is_suspicious": False,
                            "message": f"✅ Домену {age_days} дней", "risk_increase": 0}
        except Exception:
            return {"age_days": None, "is_suspicious": False,
                    "message": "Не удалось проверить возраст домена", "risk_increase": 0}
    
    def check_suspicious_patterns(self, domain: str, path: str) -> dict:
        """Проверка на наличие подозрительных слов в URL"""
        combined = f"{domain}{path}".lower()
        found_keywords = [kw for kw in SUSPICIOUS_KEYWORDS if kw in combined]
        
        if found_keywords:
            return {
                "found": True,
                "messages": [f"⚠️ Подозрительные слова в URL: {', '.join(found_keywords[:3])}"],
                "risk_increase": min(len(found_keywords) * 5, 20)
            }
        return {"found": False, "messages": [], "risk_increase": 0}
    
    async def check_authenticity(self, url: str, domain: str, registrable_domain: str) -> dict:
        """Проверка подлинности URL (имитация брендов и опечатки)"""
        result = {
            "detected_brand": None,
            "is_authentic": True,
            "safe_alternative": None,
            "warnings": [],
            "risk_increase": 0,
            "is_typo": False
        }
        
        # Проверка на имитацию известных брендов и опечатки
        for brand_domain, brand_info in self.brands_db.items():
            # Проверка опечатки (typosquatting)
            if self.is_typo_squatting(registrable_domain, brand_domain):
                result["detected_brand"] = brand_info
                result["is_authentic"] = False
                result["is_typo"] = True
                result["warnings"].append(
                    f"⚠️ ВАРИАНТ: Домен '{registrable_domain}' очень похож на официальный домен '{brand_domain}'"
                )
                result["risk_increase"] = 35  # +35% за опечатку (средний уровень)
                result["safe_alternative"] = f"https://{brand_domain}"
                continue
            
            # Проверка прямой имитации бренда в поддомене
            if brand_domain in domain:
                if registrable_domain != brand_domain:
                    result["detected_brand"] = brand_info
                    result["is_authentic"] = False
                    result["warnings"].append(
                        f"⚠️ Ссылка имитирует {brand_info['name']} (использует подозрительный домен)"
                    )
                    result["risk_increase"] = 60  # +60% за прямую имитацию (опасный уровень)
                    result["safe_alternative"] = f"https://{brand_domain}"
                    break
        
        return result
    
    async def check_content(self, url: str, detected_brand: dict) -> dict:
        """Анализ содержимого страницы"""
        result = {"has_phishing_form": False, "brand_mismatch": None}
        try:
            async with httpx.AsyncClient(follow_redirects=True, timeout=10.0) as client:
                response = await client.get(url)
                soup = BeautifulSoup(response.text, 'html.parser')
                
                if soup.find_all('input', {'type': 'password'}):
                    result["has_phishing_form"] = True
        except Exception:
            pass
        return result
    
    def calculate_risk_level(self, risk_score: int) -> dict:
        """Определяет уровень угрозы на основе балла риска"""
        if risk_score <= THRESHOLDS["safe_max"]:
            return {"level": "safe", "text": "Безопасно", "icon": "🟢", "risk_score": risk_score}
        elif risk_score <= THRESHOLDS["suspicious_max"]:
            return {"level": "suspicious", "text": "Средний уровень угрозы", "icon": "🟡", "risk_score": risk_score}
        else:
            return {"level": "dangerous", "text": "ОПАСНО", "icon": "🔴", "risk_score": risk_score}
    
    async def check_url(self, url: str) -> dict:
        """Основной метод проверки URL"""
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        try:
            parsed = urlparse(url)
            domain = parsed.netloc.lower()
            protocol = parsed.scheme.lower()
            
            extracted = tldextract.extract(url)
            registrable_domain = f"{extracted.domain}.{extracted.suffix}" if extracted.domain else domain
            
            # Инициализация результата
            result = {
                "url": url,
                "protocol": protocol,
                "is_authentic": True,
                "risk_score": 0,
                "risk_level": "safe",
                "risk_text": "",
                "risk_icon": "",
                "warnings": [],
                "critical_findings": [],
                "safe_alternative": None,
                "detected_brand": None,
                "ssl_valid": None,
                "domain_age_days": None,
                "has_redirect": False,
                "redirect_count": 0,
                "redirects": [],
                "final_url": url
            }
            
            # 1. Проверка редиректов и сокращателей
            redirect_check = await self.check_redirects(url)
            result["has_redirect"] = redirect_check["count"] > 0
            result["redirect_count"] = redirect_check["count"]
            result["redirects"] = redirect_check["redirects"]
            result["final_url"] = redirect_check["final_url"]
            if redirect_check["warnings"]:
                result["warnings"].extend(redirect_check["warnings"])
                result["risk_score"] += redirect_check["risk_increase"]
                if redirect_check["is_suspicious"]:
                    result["critical_findings"].append("Использование сокращателя ссылок или подозрительной переадресации")
            
            # 2. Проверка SSL и протокола
            protocol_check = await self.check_ssl_and_protocol(url, protocol, domain)
            result["ssl_valid"] = protocol_check["ssl_valid"]
            result["certificate_info"] = protocol_check["certificate_info"]
            if protocol_check["warnings"]:
                result["warnings"].extend(protocol_check["warnings"])
                result["risk_score"] += protocol_check["risk_increase"]
                if protocol_check["is_http"]:
                    result["critical_findings"].append("Использование незащищенного протокола HTTP")
            
            # 3. Проверка возраста домена
            age_check = await self.check_domain_age(domain)
            result["domain_age_days"] = age_check["age_days"]
            if age_check["is_suspicious"]:
                result["warnings"].append(age_check["message"])
                result["risk_score"] += age_check["risk_increase"]
            
            # 4. Проверка подозрительных паттернов
            pattern_check = self.check_suspicious_patterns(domain, parsed.path)
            if pattern_check["found"]:
                result["warnings"].extend(pattern_check["messages"])
                result["risk_score"] += pattern_check["risk_increase"]
            
            # 5. Проверка подлинности (имитация брендов и опечатки)
            auth_check = await self.check_authenticity(url, domain, registrable_domain)
            if auth_check["warnings"]:
                result["warnings"].extend(auth_check["warnings"])
                result["risk_score"] += auth_check["risk_increase"]
            result["detected_brand"] = auth_check["detected_brand"]
            result["safe_alternative"] = auth_check["safe_alternative"]
            if auth_check["is_typo"]:
                result["critical_findings"].append("Обнаружена опечатка в домене — возможен фишинг")
            if auth_check["detected_brand"] and not auth_check["is_typo"]:
                result["critical_findings"].append(f"Прямая имитация бренда {auth_check['detected_brand']['name']}")
            
            # 6. Проверка содержимого
            content_check = await self.check_content(url, result["detected_brand"])
            if content_check["has_phishing_form"]:
                result["warnings"].append("⚠️ Обнаружена форма ввода пароля на подозрительном сайте")
                result["risk_score"] += 25
                result["critical_findings"].append("Обнаружена форма для ввода пароля")
            
            # 7. Расчет итогового уровня риска
            risk_result = self.calculate_risk_level(min(result["risk_score"], 100))
            result["risk_score"] = risk_result["risk_score"]
            result["risk_level"] = risk_result["level"]
            result["risk_text"] = risk_result["text"]
            result["risk_icon"] = risk_result["icon"]
            
            # 8. Финальная проверка подлинности
            if result["risk_level"] != "safe":
                result["is_authentic"] = False
            
            return result
            
        except Exception as e:
            return {
                "url": url,
                "is_authentic": False,
                "risk_score": 50,
                "risk_level": "suspicious",
                "risk_text": "Средний уровень угрозы",
                "risk_icon": "🟡",
                "warnings": [f"Ошибка при проверке: {str(e)[:100]}"],
                "critical_findings": [],
                "safe_alternative": None,
                "detected_brand": None,
                "ssl_valid": False,
                "domain_age_days": None,
                "has_redirect": False,
                "redirect_count": 0,
                "redirects": [],
                "final_url": url
            }


checker = URLChecker()