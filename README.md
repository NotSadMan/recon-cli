# Recon CLI Tool

**Recon CLI Tool** — асинхронный инструмент на Python для сбора информации о доменах и поддоменах через API:
- **Shodan** — поиск открытых портов по IP.
- **SecurityTrails** — получение списка поддоменов.
- **WhoisXML** — получение доменов/поддоменов и проверка их через Shodan.

Все результаты сохраняются в текстовые файлы для дальнейшей обработки.

---

## 📦 Установка

1. Клонируйте репозиторий:
```bash
git clone https://github.com/notsadman/recon-cli.git
cd recon-cli
```
2. Установите зависимости:

```bash
pip install -r requirements.txt
```
3. Создайте файл .env и вставьте в него ваши API-ключи:

```env
SHODAN_API_KEY=your_shodan_api_key_here
CENSYS_API_ID=your_censys_id
CENSYS_API_SECRET=your_censys_secret
SECURITYTRAILS_API_KEY=your_securitytrails_key
WHOISXML_API_KEY=your_whoisxml_key
```
---

## 🚀 Запуск
**1. Проверка доменов через Shodan**

Сканирует IP каждого домена, получает список открытых портов.

```bash
python cli.py shodan -f domains.txt
```
- **-f domains.txt — файл с доменами (через запятую или построчно).**

- Результат сохранится в **domains.txt_shodan.txt.**
---
**2. Получение поддоменов через SecurityTrails**
```bash
python cli.py securitytrails -f domains.txt
```
- Возвращает список поддоменов для каждого домена.

- Результат сохранится в **domains.txt_securitytrails.txt.**
---
**3. Получение доменов и поддоменов через WhoisXML**
```bash
python cli.pywhoisxml -d example.com
```
**Можно фильтровать поддомены:**

```bash
python cli.py whoisxml -d amazon.com --include aws* --exclude "*portal*" "*beta*"
```
- **--include** — список поддоменов, которые нужно включить (wildcard * поддерживается).

- **--exclude** — список поддоменов, которые нужно исключить.

Результат сохранится в **example.com_whoisxml.txt.**

