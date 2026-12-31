# 標準入力の祝日一覧（tools/holidays.blood の出力）を、内閣府のデータと比べる
import csv, datetime, io, sys, urllib.request
URL = "https://www8.cao.go.jp/chosei/shukujitsu/syukujitsu.csv"
FIRST = 2022
mine = {datetime.date.fromisoformat(r[0]): r[1] for r in csv.reader(sys.stdin)}
rows = list(csv.reader(io.StringIO(urllib.request.urlopen(URL, timeout=60).read().decode("cp932"))))[1:]
official = {datetime.date(*map(int, r[0].split("/"))): r[1] for r in rows}
official = {d: n for d, n in official.items() if d.year >= FIRST}
last = max(d.year for d in official)
mine = {d: n for d, n in mine.items() if d.year <= last}
bad = [f"{d} 内閣府={official.get(d)} koyomi={mine.get(d)}" for d in sorted(official.keys() | mine.keys())
       # 振替休日と国民の休日は、内閣府のデータではどちらも「休日」
       if not (d in official and d in mine and (official[d] == mine[d] or official[d].startswith("休日")))]
print(f"{FIRST}〜{last}年、{len(official)}件を比較。違い: {len(bad)}件", *bad, sep="\n")
sys.exit(1 if bad or len(official) < 100 else 0)
