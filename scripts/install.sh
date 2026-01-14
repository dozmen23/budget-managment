# install.sh
# --------------------------------------------------
# requirements.txt içerisindeki tüm paketleri kurar.
# 'pip install -r requirements.txt' işlemini otomatik yapar.
# --------------------------------------------------

#!/bin/bash

echo "[+] Installing required Python packages..."
source venv/bin/activate

pip install -r requirements.txt

echo "[✓] Installation completed."
