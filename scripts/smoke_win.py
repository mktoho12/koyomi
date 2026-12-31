# Windows の疑似コンソールで起動し、描画と q での終了を確かめる（要 pywinpty）
import os, sys, time
from winpty import PtyProcess
p = PtyProcess.spawn([sys.argv[1]], dimensions=(40, 110))
out, sent, end = "", False, time.time() + 20
while time.time() < end and p.isalive():
    try: out += p.read(65536)
    except EOFError: break
    if not sent and "師走" in out and "終了" in out: p.write("q"); sent = True
time.sleep(1)
full = "48;2;" in out  # WT_SESSION が無くてもフルカラーで描くこと
print("truecolor:", full, "drawn:", sent, "exit:", p.exitstatus, "chars:", len(out))
# 日本語の Windows と同じ文字コードでも、--help が化けないこと
with open("help932.bat", "w") as f: f.write(f'@chcp 932 >nul\n@"{os.path.abspath(sys.argv[1])}" --help\n')
h = PtyProcess.spawn(["cmd", "/c", "help932.bat"], dimensions=(40, 110)); text = ""
while True:
    try: text += h.read(65536)
    except EOFError: break
ok = "カレンダー" in text and "不具合の報告" in text
print("help cp932:", ok)
sys.exit(0 if ok and full and sent and not p.isalive() and p.exitstatus == 0 else 1)
