# reset_db.sh 
# --------------------------------------------------
# Veritabanını tamamen sıfırlar. !!!!!!!!!!!!!!!
# budget.db dosyasını siler ve migrations çalıştırır.
# Geliştirme sırasında test verilerini temizlemek için kullanılır.
# --------------------------------------------------


#!/bin/bash

echo "[!] Resetting database..."
rm -f budget.db
python3 - <<EOF
from database.migrations import init_db
init_db()
EOF

echo "[✓] Database reset complete."
