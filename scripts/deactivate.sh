# deactivate.sh
# --------------------------------------------------
# Virtual environment'ı devre dışı bırakır.
# Node.js'teki "stop dev server" benzeri.
# --------------------------------------------------

#!/bin/bash

echo "[+] Deactivating virtual environment..."
deactivate 2>/dev/null || echo "Virtual environment was not active."
echo "[✓] Deactivated."
