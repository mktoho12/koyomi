# Windows の疑似コンソールで日本語と英語の両方で起動し、描画と q での終了を確かめる（要 pywinpty）
import ctypes, os, re, sys, time
from winpty import PtyProcess
exe = os.path.abspath(sys.argv[1])
for k in ("LC_ALL", "LC_MESSAGES", "LANG"): os.environ.pop(k, None)
def run(args, words):
    p = PtyProcess.spawn([exe] + args, dimensions=(40, 110))
    out, sent, end = "", False, time.time() + 20
    while time.time() < end and p.isalive():
        try: out += p.read(65536)
        except EOFError: break
        if not sent and all(w in out for w in words): p.write("q"); sent = True
    time.sleep(1)
    return sent and not p.isalive() and p.exitstatus == 0, out
ja, text = run(["--lang", "ja"], ["師走", "終了"])
full = "48;2;" in text  # WT_SESSION が無くてもフルカラーで描くこと
en, text = run(["--lang", "en"], ["December", "quit"])
clean = not re.search("[\u3040-\u30ff\u4e00-\u9fff]", text)
# 指定がなければ、Windows の表示言語に合わせること
ui = ctypes.windll.kernel32.GetUserDefaultUILanguage()
auto, _ = run([], ["師走"] if ui & 0x3FF == 0x11 else ["December"])
# 日本語の Windows と同じ文字コードでも、--help が化けないこと
with open("help932.bat", "w") as f: f.write(f'@chcp 932 >nul\n@"{exe}" --lang ja --help\n')
h = PtyProcess.spawn(["cmd", "/c", "help932.bat"], dimensions=(40, 110)); text = ""
while True:
    try: text += h.read(65536)
    except EOFError: break
help_ok = "カレンダー" in text and "不具合の報告" in text
print("ja:", ja, "truecolor:", full, "en:", en, "no Japanese in en:", clean, "auto:", auto, hex(ui), "help cp932:", help_ok)
sys.exit(0 if ja and full and en and clean and auto and help_ok else 1)
