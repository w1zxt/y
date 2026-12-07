# HookDeck

## Русский

Локальный инспектор вебхуков: приём POST, ограничение тела, опциональная проверка HMAC-SHA256, история последних 100 запросов и JSON-вывод. Только localhost; не выставляйте в интернет.

Python 3.11+. Запуск:

```bash
python -m hookdeck --port 8788
# POST to http://127.0.0.1:8788/hook
# View http://127.0.0.1:8788/events
```

Тесты: `python -m unittest discover -s tests -v`.

## English

Loopback webhook inspector: POST capture, body size limit, optional HMAC-SHA256 verification, recent 100 requests and JSON inspection. Never expose directly to the internet.

Python 3.11+. Usage:

```bash
python -m hookdeck --port 8788
# POST to http://127.0.0.1:8788/hook
# View http://127.0.0.1:8788/events
```

Tests: `python -m unittest discover -s tests -v`.

Optional environment variable `HOOKDECK_SECRET` enables signature verification. Captured payloads may contain private data: do not send secrets or real customer data. / Переменная `HOOKDECK_SECRET` включает проверку подписи. Не отправляйте реальные секреты и персональные данные.
