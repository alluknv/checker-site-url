"""Расширенная база данных известных брендов и официальных доменов"""

BRANDS_DATABASE = {
    # ========== ТЕХНОЛОГИЧЕСКИЕ ГИГАНТЫ ==========
    "google.com": {
        "name": "Google",
        "category": "tech",
        "valid_domains": [
            "google.com", "google.ru", "google.by", "google.kz", "google.ua",
            "youtube.com", "youtu.be", "gmail.com", "googlemail.com",
            "accounts.google.com", "mail.google.com", "drive.google.com",
            "docs.google.com", "photos.google.com", "play.google.com",
            "news.google.com", "maps.google.com", "translate.google.com",
            "calendar.google.com", "meet.google.com", "classroom.google.com"
        ],
        "warning_keywords": ["login", "signin", "verify", "secure", "account", "confirm", "authenticate"],
        "logo": "🔍",
        "countries": ["global", "ru", "by", "kz", "ua"]
    },
    "apple.com": {
        "name": "Apple",
        "category": "tech",
        "valid_domains": [
            "apple.com", "icloud.com", "appleid.apple.com", "itunes.apple.com",
            "apps.apple.com", "support.apple.com", "developer.apple.com",
            "music.apple.com", "tv.apple.com", "podcasts.apple.com"
        ],
        "warning_keywords": ["appleid", "verify", "secure", "account", "icloud"],
        "logo": "🍎"
    },
    "microsoft.com": {
        "name": "Microsoft",
        "category": "tech",
        "valid_domains": [
            "microsoft.com", "live.com", "outlook.com", "office.com",
            "azure.com", "onedrive.com", "sharepoint.com", "teams.microsoft.com",
            "github.com", "windows.com", "bing.com", "msn.com",
            "xbox.com", "linkedin.com"
        ],
        "warning_keywords": ["login", "verify", "account", "secure", "outlook", "office365"],
        "logo": "🪟"
    },
    "amazon.com": {
        "name": "Amazon",
        "category": "ecommerce",
        "valid_domains": [
            "amazon.com", "amazon.co.uk", "amazon.de", "amazon.fr",
            "amazon.es", "amazon.it", "amazon.ca", "amazon.com.au",
            "amazon.jp", "amazon.cn", "primevideo.com", "audible.com",
            "twitch.tv"
        ],
        "warning_keywords": ["login", "verify", "account", "prime", "order"],
        "logo": "📦"
    },
    "meta.com": {
        "name": "Meta",
        "category": "social",
        "valid_domains": [
            "facebook.com", "fb.com", "messenger.com", "instagram.com",
            "whatsapp.com", "threads.net", "meta.com", "oculus.com"
        ],
        "warning_keywords": ["login", "verify", "secure", "account"],
        "logo": "📘"
    },
    "twitter.com": {
        "name": "Twitter/X",
        "category": "social",
        "valid_domains": ["twitter.com", "x.com", "t.co"],
        "warning_keywords": ["login", "verify", "secure", "account"],
        "logo": "🐦"
    },
    "netflix.com": {
        "name": "Netflix",
        "category": "streaming",
        "valid_domains": ["netflix.com", "netflix.net", "nflxext.com", "nflximg.net", "nflxvideo.net"],
        "warning_keywords": ["login", "verify", "account", "subscription", "payment"],
        "logo": "🎬"
    },
    "spotify.com": {
        "name": "Spotify",
        "category": "streaming",
        "valid_domains": ["spotify.com", "spoti.fi", "scdn.co"],
        "warning_keywords": ["login", "verify", "account", "premium"],
        "logo": "🎵"
    },
    "telegram.org": {
        "name": "Telegram",
        "category": "messenger",
        "valid_domains": ["telegram.org", "t.me", "tdesktop.com"],
        "warning_keywords": ["login", "verify", "account", "code"],
        "logo": "✈️"
    },
    "discord.com": {
        "name": "Discord",
        "category": "messenger",
        "valid_domains": ["discord.com", "discord.gg", "discordapp.com", "discord.co"],
        "warning_keywords": ["login", "verify", "nitro", "account"],
        "logo": "🎮"
    },
    "zoom.us": {
        "name": "Zoom",
        "category": "communication",
        "valid_domains": ["zoom.us", "zoom.com"],
        "warning_keywords": ["login", "verify", "meeting", "account"],
        "logo": "📹"
    },
    
    # ========== РОССИЙСКИЕ СЕРВИСЫ ==========
    "yandex.ru": {
        "name": "Яндекс",
        "category": "tech",
        "valid_domains": [
            "yandex.ru", "ya.ru", "yandex.by", "yandex.kz", "yandex.ua",
            "yandex.com", "yandex.net", "yandex.st", "yastatic.net",
            "mail.yandex.ru", "disk.yandex.ru", "music.yandex.ru",
            "kinopoisk.ru", "eda.yandex.ru", "taxi.yandex.ru"
        ],
        "warning_keywords": ["passport", "login", "verify", "secure", "mail"],
        "logo": "🧭"
    },
    "vk.com": {
        "name": "VK",
        "category": "social",
        "valid_domains": ["vk.com", "vkontakte.ru", "vk.ru", "userapi.com", "vk-cdn.net"],
        "warning_keywords": ["login", "verify", "secure", "account"],
        "logo": "💙"
    },
    "mail.ru": {
        "name": "Mail.ru",
        "category": "email",
        "valid_domains": [
            "mail.ru", "bk.ru", "inbox.ru", "list.ru", "corp.mail.ru",
            "cloud.mail.ru", "mytracker.ru", "mycdn.ru"
        ],
        "warning_keywords": ["login", "verify", "secure", "account"],
        "logo": "📧"
    },
    "ok.ru": {
        "name": "Одноклассники",
        "category": "social",
        "valid_domains": ["ok.ru", "odnoklassniki.ru"],
        "warning_keywords": ["login", "verify", "account"],
        "logo": "👥"
    },
    
    # ========== БАНКИ И ФИНАНСЫ ==========
    "sberbank.ru": {
        "name": "Сбербанк",
        "category": "banking",
        "valid_domains": [
            "sberbank.ru", "sber.ru", "online.sberbank.ru",
            "sberbank-online.ru", "sberbank-helper.ru", "sber-id.ru",
            "sberlogotype.ru", "sbermetrix.ru", "sbercrm.ru",
            "sberdisk.ru", "sbermegamarket.ru", "sbermarket.ru",
            "sberautopay.ru", "sberins.ru", "sberliga.ru"
        ],
        "warning_keywords": ["online", "auth", "payment", "confirm", "card", "sber"],
        "logo": "🏦"
    },
    "tbank.ru": {
        "name": "Т-Банк",
        "category": "banking",
        "valid_domains": ["tbank.ru", "tinkoff.ru", "tinkoffbank.ru", "tinkoffjournal.ru"],
        "warning_keywords": ["login", "auth", "payment", "card"],
        "logo": "💳"
    },
    "vtb.ru": {
        "name": "ВТБ",
        "category": "banking",
        "valid_domains": ["vtb.ru", "vtb24.ru", "vtb-direct.ru"],
        "warning_keywords": ["login", "online", "auth", "payment"],
        "logo": "🏛️"
    },
    "alfabank.ru": {
        "name": "Альфа-Банк",
        "category": "banking",
        "valid_domains": ["alfabank.ru", "alfabank.com", "alfadirect.ru"],
        "warning_keywords": ["login", "online", "auth", "payment"],
        "logo": "🔷"
    },
    "gazprombank.ru": {
        "name": "Газпромбанк",
        "category": "banking",
        "valid_domains": ["gazprombank.ru", "gp-bank.ru"],
        "warning_keywords": ["login", "online", "auth"],
        "logo": "🏭"
    },
    "raiffeisen.ru": {
        "name": "Райффайзенбанк",
        "category": "banking",
        "valid_domains": ["raiffeisen.ru", "raif.ru"],
        "warning_keywords": ["login", "online", "auth"],
        "logo": "🟢"
    },
    "open.ru": {
        "name": "Открытие",
        "category": "banking",
        "valid_domains": ["open.ru", "otkritie.ru"],
        "warning_keywords": ["login", "online", "auth"],
        "logo": "🔓"
    },
    "psbank.ru": {
        "name": "Почта Банк",
        "category": "banking",
        "valid_domains": ["psbank.ru", "pochtabank.ru"],
        "warning_keywords": ["login", "online", "auth"],
        "logo": "📮"
    },
    "rshb.ru": {
        "name": "Россельхозбанк",
        "category": "banking",
        "valid_domains": ["rshb.ru", "rosselhozbank.ru"],
        "warning_keywords": ["login", "online", "auth"],
        "logo": "🌾"
    },
    "uralsib.ru": {
        "name": "Уралсиб",
        "category": "banking",
        "valid_domains": ["uralsib.ru", "uralsibbank.ru"],
        "warning_keywords": ["login", "online", "auth"],
        "logo": "🐅"
    },
    "mkb.ru": {
        "name": "МКБ",
        "category": "banking",
        "valid_domains": ["mkb.ru", "moskombank.ru"],
        "warning_keywords": ["login", "online", "auth"],
        "logo": "🏢"
    },
    "sovcombank.ru": {
        "name": "Совкомбанк",
        "category": "banking",
        "valid_domains": ["sovcombank.ru", "sovcom.ru"],
        "warning_keywords": ["login", "online", "auth"],
        "logo": "🔴"
    },
    "homecredit.ru": {
        "name": "Хоум Кредит",
        "category": "banking",
        "valid_domains": ["homecredit.ru", "homebank.ru"],
        "warning_keywords": ["login", "online", "auth"],
        "logo": "🏠"
    },
    
    # ========== ПЛАТЕЖНЫЕ СИСТЕМЫ ==========
    "paypal.com": {
        "name": "PayPal",
        "category": "payment",
        "valid_domains": ["paypal.com", "paypal.me", "paypalobjects.com"],
        "warning_keywords": ["login", "verify", "secure", "account", "payment"],
        "logo": "💸"
    },
    "webmoney.ru": {
        "name": "WebMoney",
        "category": "payment",
        "valid_domains": ["webmoney.ru", "wmtransfer.com", "wm.ru"],
        "warning_keywords": ["login", "verify", "auth", "purse"],
        "logo": "💱"
    },
    "qiwi.com": {
        "name": "QIWI",
        "category": "payment",
        "valid_domains": ["qiwi.com", "qwapi.com"],
        "warning_keywords": ["login", "verify", "payment"],
        "logo": "💜"
    },
    "yoomoney.ru": {
        "name": "ЮMoney",
        "category": "payment",
        "valid_domains": ["yoomoney.ru", "yandexmoney.ru", "money.yandex.ru"],
        "warning_keywords": ["login", "verify", "payment", "wallet"],
        "logo": "💰"
    },
    "stripe.com": {
        "name": "Stripe",
        "category": "payment",
        "valid_domains": ["stripe.com", "stripe.network"],
        "warning_keywords": ["login", "verify", "payment", "account"],
        "logo": "⚡"
    },
    
    # ========== МАРКЕТПЛЕЙСЫ ==========
    "ozon.ru": {
        "name": "Ozon",
        "category": "ecommerce",
        "valid_domains": ["ozon.ru", "ozon.by", "ozon.kz", "ozonbrand.ru", "ozoncdn.ru"],
        "warning_keywords": ["login", "auth", "payment", "confirm", "order"],
        "logo": "📦"
    },
    "wildberries.ru": {
        "name": "Wildberries",
        "category": "ecommerce",
        "valid_domains": ["wildberries.ru", "wildberries.by", "wildberries.kz", "wbstatic.net"],
        "warning_keywords": ["login", "auth", "payment", "order"],
        "logo": "🛍️"
    },
    "lamoda.ru": {
        "name": "Lamoda",
        "category": "ecommerce",
        "valid_domains": ["lamoda.ru", "lmstatic.com"],
        "warning_keywords": ["login", "auth", "payment", "order"],
        "logo": "👗"
    },
    "avito.ru": {
        "name": "Avito",
        "category": "classifieds",
        "valid_domains": ["avito.ru", "avito.st"],
        "warning_keywords": ["login", "verify", "payment", "deal"],
        "logo": "📱"
    },
    "yula.ru": {
        "name": "Юла",
        "category": "classifieds",
        "valid_domains": ["yula.ru"],
        "warning_keywords": ["login", "verify", "payment"],
        "logo": "🟡"
    },
    "aliexpress.ru": {
        "name": "AliExpress",
        "category": "ecommerce",
        "valid_domains": ["aliexpress.ru", "aliexpress.com"],
        "warning_keywords": ["login", "verify", "payment", "order"],
        "logo": "🛒"
    },
    "sbermegamarket.ru": {
        "name": "Мегамаркет",
        "category": "ecommerce",
        "valid_domains": ["sbermegamarket.ru", "megamarket.ru"],
        "warning_keywords": ["login", "auth", "payment", "order"],
        "logo": "🛍️"
    },
    
    # ========== ГОСУДАРСТВЕННЫЕ УСЛУГИ ==========
    "gosuslugi.ru": {
        "name": "Госуслуги",
        "category": "government",
        "valid_domains": ["gosuslugi.ru", "esia.gosuslugi.ru", "login.gosuslugi.ru"],
        "warning_keywords": ["login", "auth", "confirm", "esia", "snils", "passport"],
        "logo": "🏛️"
    },
    "nalog.ru": {
        "name": "ФНС России",
        "category": "government",
        "valid_domains": ["nalog.ru", "fns.ru"],
        "warning_keywords": ["login", "auth", "tax", "personal"],
        "logo": "📊"
    },
    "pfr.gov.ru": {
        "name": "СФР",
        "category": "government",
        "valid_domains": ["pfr.gov.ru", "sfr.gov.ru"],
        "warning_keywords": ["login", "auth", "snils"],
        "logo": "📄"
    },
    "cbr.ru": {
        "name": "ЦБ РФ",
        "category": "government",
        "valid_domains": ["cbr.ru", "cbrf.ru"],
        "warning_keywords": ["login", "auth", "banking"],
        "logo": "🏦"
    },
    "mos.ru": {
        "name": "Мос.ру",
        "category": "government",
        "valid_domains": ["mos.ru", "mosgorspravka.ru"],
        "warning_keywords": ["login", "auth", "moscow"],
        "logo": "🏛️"
    },
    
    # ========== ПОЧТОВЫЕ И КУРЬЕРСКИЕ СЛУЖБЫ ==========
    "cdek.ru": {
        "name": "СДЭК",
        "category": "delivery",
        "valid_domains": ["cdek.ru", "cdek.com"],
        "warning_keywords": ["login", "track", "delivery", "payment"],
        "logo": "🚚"
    },
    "boxberry.ru": {
        "name": "Boxberry",
        "category": "delivery",
        "valid_domains": ["boxberry.ru"],
        "warning_keywords": ["login", "track", "delivery"],
        "logo": "📦"
    },
    "russianpost.ru": {
        "name": "Почта России",
        "category": "delivery",
        "valid_domains": ["russianpost.ru", "pochta.ru", "pochta-rossii.ru"],
        "warning_keywords": ["track", "delivery", "login"],
        "logo": "✉️"
    },
    "dpd.ru": {
        "name": "DPD",
        "category": "delivery",
        "valid_domains": ["dpd.ru", "dpd.com"],
        "warning_keywords": ["track", "delivery"],
        "logo": "🔴"
    },
    
    # ========== ОБРАЗОВАТЕЛЬНЫЕ ПЛАТФОРМЫ ==========
    "uchi.ru": {
        "name": "Учи.ру",
        "category": "education",
        "valid_domains": ["uchi.ru"],
        "warning_keywords": ["login", "student", "class"],
        "logo": "📚"
    },
    "foxford.ru": {
        "name": "Фоксфорд",
        "category": "education",
        "valid_domains": ["foxford.ru"],
        "warning_keywords": ["login", "course", "lesson"],
        "logo": "🦊"
    },
    "skillbox.ru": {
        "name": "Skillbox",
        "category": "education",
        "valid_domains": ["skillbox.ru"],
        "warning_keywords": ["login", "course", "payment"],
        "logo": "💻"
    },
    "stepik.org": {
        "name": "Stepik",
        "category": "education",
        "valid_domains": ["stepik.org"],
        "warning_keywords": ["login", "course"],
        "logo": "📖"
    },
    
    # ========== ИГРОВЫЕ ПЛАТФОРМЫ ==========
    "steampowered.com": {
        "name": "Steam",
        "category": "gaming",
        "valid_domains": ["steampowered.com", "steamcommunity.com", "steamstatic.com", "steamgames.com"],
        "warning_keywords": ["login", "verify", "account", "gift"],
        "logo": "🎮"
    },
    "epicgames.com": {
        "name": "Epic Games",
        "category": "gaming",
        "valid_domains": ["epicgames.com", "epicgames.dev"],
        "warning_keywords": ["login", "verify", "account", "free"],
        "logo": "🎯"
    },
    "roblox.com": {
        "name": "Roblox",
        "category": "gaming",
        "valid_domains": ["roblox.com", "rbx.com"],
        "warning_keywords": ["login", "verify", "robux", "account"],
        "logo": "🧸"
    },
    "minecraft.net": {
        "name": "Minecraft",
        "category": "gaming",
        "valid_domains": ["minecraft.net", "mojang.com"],
        "warning_keywords": ["login", "verify", "account"],
        "logo": "⛏️"
    },
    
    # ========== ЗДОРОВЬЕ И МЕДИЦИНА ==========
    "emias.info": {
        "name": "ЕМИАС",
        "category": "health",
        "valid_domains": ["emias.info", "emias.ru"],
        "warning_keywords": ["login", "appointment", "doctor"],
        "logo": "🏥"
    },
    "goszdrav.ru": {
        "name": "Госздрав",
        "category": "health",
        "valid_domains": ["goszdrav.ru"],
        "warning_keywords": ["login", "appointment"],
        "logo": "💊"
    },
    
    # ========== ДОМЕНЫ ОБЩЕГО НАЗНАЧЕНИЯ ==========
    ".gov.ru": {
        "name": "Правительственные сайты",
        "category": "government",
        "valid_domains": [],
        "pattern": r".*\.gov\.ru$",
        "warning_keywords": [],
        "logo": "🏛️"
    },
    ".edu.ru": {
        "name": "Образовательные учреждения",
        "category": "education",
        "valid_domains": [],
        "pattern": r".*\.edu\.ru$",
        "warning_keywords": [],
        "logo": "🎓"
    },
    ".ac.ru": {
        "name": "Академические учреждения",
        "category": "education",
        "valid_domains": [],
        "pattern": r".*\.ac\.ru$",
        "warning_keywords": [],
        "logo": "🔬"
    }
}


# ========== РАСШИРЕННЫЙ СПИСОК ПОДОЗРИТЕЛЬНЫХ КЛЮЧЕВЫХ СЛОВ ==========
SUSPICIOUS_KEYWORDS = [
    # Английские
    'login', 'signin', 'sign-in', 'log-in', 'logon',
    'verify', 'verification', 'verif', 'validate', 'validation',
    'secure', 'security', 'safety', 'protection',
    'account', 'accounts', 'myaccount', 'useraccount',
    'update', 'upgrade', 'renew', 'reactivate',
    'confirm', 'confirmation', 'confirming',
    'authenticate', 'authentication', 'auth', '2fa',
    'restore', 'recover', 'recovery', 'reset', 'password-reset',
    'unlock', 'unblock', 'unsuspend',
    'warning', 'alert', 'notice', 'important',
    'suspended', 'limited', 'restricted', 'blocked',
    'unusual', 'suspicious', 'activity', 'unusual-activity',
    'payment', 'billing', 'invoice', 'receipt', 'transaction',
    'refund', 'dispute', 'chargeback',
    'wallet', 'balance', 'deposit', 'withdraw', 'transfer',
    'gift', 'bonus', 'reward', 'promo', 'coupon', 'discount',
    'winner', 'winning', 'prize', 'lottery', 'sweepstakes',
    'free', 'offer', 'deal', 'special',
    'verifynow', 'verify-now', 'verifyaccount', 'accountverify',
    'securelogin', 'loginsecure', 'secureaccount',
    
    # Русские
    'вход', 'войти', 'авторизация', 'логин',
    'подтвердить', 'верификация', 'проверка',
    'безопасность', 'защита',
    'аккаунт', 'учетнаязапись', 'личныйкабинет',
    'обновить', 'восстановить', 'сбросить',
    'предупреждение', 'внимание', 'важно',
    'заблокирован', 'ограничен', 'приостановлен',
    'платеж', 'оплата', 'счет', 'квитанция',
    'кошелек', 'баланс', 'пополнить', 'вывести',
    'подарок', 'бонус', 'скидка', 'акция',
    'выигрыш', 'приз', 'лотерея',
    'бесплатно', 'спецпредложение'
]

# ========== РАСШИРЕННЫЕ ПАТТЕРНЫ ДЛЯ ОПЕЧАТОК ==========
TYPO_PATTERNS = {
    '0': 'o', '1': 'i', '3': 'e', '4': 'a', '5': 's',
    '6': 'g', '7': 't', '8': 'b', '9': 'g',
    'oo': 'oo', 'rn': 'm', 'vv': 'w', 'cl': 'd',
    'rn': 'm', 'vv': 'w', 'vvv': 'w',
    'corn': 'com', 'c0m': 'com', 'cоm': 'com',  # о кириллическая
    'rи': 'ru',  # и кириллическая
}


# ========== ДОВЕРЕННЫЕ ПРОТОКОЛЫ И ТИПЫ СЕРТИФИКАТОВ ==========
TRUSTED_PROTOCOLS = {
    "https": {
        "name": "HTTPS (HTTP Secure)",
        "description": "Защищенная версия HTTP с шифрованием TLS/SSL",
        "security_level": "high",
        "port": 443
    },
    "hsts": {
        "name": "HSTS (HTTP Strict Transport Security)",
        "description": "Принудительное использование HTTPS для всех соединений",
        "security_level": "high",
        "note": "Технология, а не протокол. Заставляет браузер использовать только HTTPS"
    },
    "wss": {
        "name": "WSS (WebSocket Secure)",
        "description": "Защищенные WebSocket-соединения через TLS",
        "security_level": "high",
        "port": 443
    },
    "tls": {
        "name": "TLS (Transport Layer Security)",
        "description": "Протокол шифрования транспортного уровня",
        "security_level": "high",
        "versions": ["TLS 1.2", "TLS 1.3"]
    },
    "ssl": {
        "name": "SSL (Secure Sockets Layer)",
        "description": "Устаревший протокол шифрования (заменен на TLS)",
        "security_level": "deprecated",
        "note": "Рекомендуется использовать TLS"
    },
    "http": {
        "name": "HTTP (HyperText Transfer Protocol)",
        "description": "Незащищенный протокол передачи данных",
        "security_level": "none",
        "port": 80,
        "warning": "Данные передаются в открытом виде"
    },
    "sftp": {
        "name": "SFTP (SSH File Transfer Protocol)",
        "description": "Защищенный протокол передачи файлов через SSH",
        "security_level": "high",
        "port": 22
    },
    "ftps": {
        "name": "FTPS (FTP Secure)",
        "description": "FTP с шифрованием TLS/SSL",
        "security_level": "medium",
        "port": 990
    },
    "smtps": {
        "name": "SMTPS (SMTP Secure)",
        "description": "Защищенный протокол отправки почты",
        "security_level": "high",
        "port": 465
    },
    "imaps": {
        "name": "IMAPS (IMAP Secure)",
        "description": "Защищенный протокол получения почты",
        "security_level": "high",
        "port": 993
    },
    "pop3s": {
        "name": "POP3S (POP3 Secure)",
        "description": "Защищенный протокол получения почты",
        "security_level": "high",
        "port": 995
    },
    "ldaps": {
        "name": "LDAPS (LDAP Secure)",
        "description": "Защищенный протокол каталогов",
        "security_level": "high",
        "port": 636
    },
    "quic": {
        "name": "QUIC (Quick UDP Internet Connections)",
        "description": "Современный протокол от Google, используемый в HTTP/3",
        "security_level": "high",
        "note": "Использует шифрование по умолчанию"
    },
    "http3": {
        "name": "HTTP/3",
        "description": "Третья версия HTTP на базе QUIC",
        "security_level": "high",
        "note": "Шифрование встроено в протокол"
    },
    "ipsec": {
        "name": "IPsec (IP Security)",
        "description": "Протокол шифрования IP-пакетов на сетевом уровне",
        "security_level": "high"
    },
    "ssh": {
        "name": "SSH (Secure Shell)",
        "description": "Защищенный протокол удаленного доступа",
        "security_level": "high",
        "port": 22
    },
    "dnscrypt": {
        "name": "DNSCrypt",
        "description": "Шифрование DNS-запросов",
        "security_level": "high"
    },
    "dns-over-tls": {
        "name": "DoT (DNS over TLS)",
        "description": "DNS-запросы через TLS",
        "security_level": "high",
        "port": 853
    },
    "dns-over-https": {
        "name": "DoH (DNS over HTTPS)",
        "description": "DNS-запросы через HTTPS",
        "security_level": "high",
        "port": 443
    },
    "webrtc": {
        "name": "WebRTC",
        "description": "Протокол для реального времени с шифрованием",
        "security_level": "medium",
        "note": "Шифрование DTLS обязательно"
    }
}


# ========== ДОВЕРЕННЫЕ РАСШИРЕНИЯ ФАЙЛОВ ==========
TRUSTED_EXTENSIONS = {
    "images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp", ".ico"],
    "documents": [".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".rtf"],
    "archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "audio": [".mp3", ".wav", ".flac", ".ogg", ".m4a"],
    "video": [".mp4", ".avi", ".mkv", ".mov", ".webm", ".flv"]
}


# ========== ФУНКЦИЯ ДЛЯ ПРОВЕРКИ ПРОТОКОЛА ==========
def get_protocol_info(protocol):
    """Возвращает информацию о протоколе безопасности"""
    protocol_lower = protocol.lower().replace("://", "")
    if protocol_lower in TRUSTED_PROTOCOLS:
        return TRUSTED_PROTOCOLS[protocol_lower]
    return {
        "name": protocol_lower.upper(),
        "description": "Неизвестный или неподдерживаемый протокол",
        "security_level": "unknown"
    }