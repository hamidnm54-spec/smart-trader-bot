# Trader Hoshmand
# ربات تریدر هوشمند - نسخه آزمایشی

import time

CAPITAL = 50_000_000
SCAN_INTERVAL = 300

def scan_market():
    print("در حال بررسی بازار...")
    print("سرمایه فرضی:", CAPITAL, "تومان")
    print("اسکن بعدی ۵ دقیقه دیگر انجام می‌شود.") 

if __name__ == "__main__":
    while True:
        scan_market()
        time.sleep(SCAN_INTERVAL)