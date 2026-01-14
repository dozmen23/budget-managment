# run.sh
# --------------------------------------------------
# Uygulamayı başlatan script.
# Otomatik olarak venv'i aktifleştirir ve app.py çalıştırır.
# Node.js'teki 'npm run dev' eşdeğeridir.
# --------------------------------------------------


#!/bin/bash

echo "[+] Starting BudgetMaster..."
source venv/bin/activate
python3 app.py
