OpenRouter API кілтін алу: https://openrouter.ai/keys

Осы буманы VS Code-та ашыңыз. Терминалда manage.py файлы көрінуі керек.
PowerShell-де төмендегі командаларды ретімен орындаңыз.

py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$apiSecret = Read-Host 'OpenRouter API кілті' -AsSecureString
$env:OPENROUTER_API_KEY = [System.Net.NetworkCredential]::new('', $apiSecret).Password
.\.venv\Scripts\python.exe manage.py runserver

Браузерде http://127.0.0.1:8000/assistant/ бетін ашыңыз.
«Django-дағы view мен template айырмасын қазақша 3 тармақпен түсіндір» деп жіберіңіз.
Жауап шықса, сол кілт пен модель арқылы API қолжетімділігі расталды.
