# docs/ の HTML を作る。コードの引用は、いまの .blood ファイルから取る。使い方: python3 scripts/site.py
import re,html,pathlib
R=pathlib.Path(__file__).resolve().parent.parent; O=R/'docs'
main=(R/'main.blood').read_text(); dates=(R/'dates.blood').read_text(); pkg=(R/'package.blood').read_text()
def fn(src,start,end='\n}\n'):
    i=src.index(start); return html.escape(src[i:src.index(end,i)+len(end)].rstrip(),quote=False)
rows=["1110111011101110".replace('0',' ')]
def logo():
    art=["▀▀█ █▀█ ▀▀█ ▀▀█","█▀▀ █ █ █▀▀   █","▀▀▀ ▀▀▀ ▀▀▀   ▀"]; col=["#ff8a5c","#f9aa5a","#f4c95d"]; r=''
    for y,l in enumerate(art):
        for x,c in enumerate(l):
            if c!=' ': r+=f'<rect x="{x}" y="{y*2}" width="1.02" height="{2.02 if c=="█" else 1.02}" fill="{col[y]}"/>'
    return f'<svg viewBox="0 0 15 6" preserveAspectRatio="none" role="img" aria-label="2027">{r}</svg>'
NAV={'ja':('インストール','使い方','作り方'),'en':('Install','Usage','')}
FOOT={'ja':'作った人: <a href="https://mktoho.dev/">mktoho</a>。コードとこのページは Claude Code が書きました。祝日は<a href="https://www8.cao.go.jp/chosei/shukujitsu/gaiyou.html">内閣府のページ</a>で確かめています。',
'en':'Made by <a href="https://mktoho.dev/">mktoho</a>. The code and this page were written by Claude Code. Holidays are checked against the <a href="https://www8.cao.go.jp/chosei/shukujitsu/gaiyou.html">Cabinet Office of Japan</a> (in Japanese).'}
def page(title,desc,path,up,body,script='',lang='ja'):
    home=up if lang=='ja' else ''
    a,b,c=NAV[lang]
    nav=f'<a href="{home}#install">{a}</a><a href="{home}#usage">{b}</a>'+(f'<a href="{up}making/">{c}</a>' if c else '')+'<a href="https://github.com/mktoho12/koyomi">GitHub</a>'
    nav+='<a href="../" lang="ja" hreflang="ja">日本語</a>' if lang=='en' else f'<a href="{up}en/" lang="en" hreflang="en">English</a>'
    alt='' if path=='making/' else '\n<link rel="alternate" hreflang="ja" href="https://koyomi.mktoho.dev/">\n<link rel="alternate" hreflang="en" href="https://koyomi.mktoho.dev/en/">\n<link rel="alternate" hreflang="x-default" href="https://koyomi.mktoho.dev/en/">'
    og='og-en.png' if lang=='en' else 'og.png'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://koyomi.mktoho.dev/{path}">{alt}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://koyomi.mktoho.dev/{path}">
<meta property="og:image" content="https://koyomi.mktoho.dev/{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=BIZ+UDPGothic:wght@400;700&family=BIZ+UDGothic:wght@400;700&family=JetBrains+Mono:wght@400;700&display=swap">
<link rel="stylesheet" href="{up}style.css">
</head>
<body>
<div class="wrap">
<header class="top"><a class="name" href="{home or './'}">koyomi</a><nav>{nav}</nav></header>
{body}
<footer>{FOOT[lang]}</footer>
</div>
{script}<script src="{up}copy.js"></script>
</body>
</html>
'''
index=f'''<main>
<div class="lead"><h1>ターミナルで開く、1年のカレンダー</h1>
<p>1年を1画面に並べて、日曜と祝日を赤、土曜を青で表示します。新しいプログラミング言語 Blood で書いた、小さなプログラムです。</p></div>
<div class="term" id="demo" tabindex="0" role="group" aria-label="カレンダーのブラウザ版。矢印キーで日、n と p で月、N と P で年を移動">
<div class="hd"><svg viewBox="0 0 15 6" preserveAspectRatio="none" aria-hidden="true"></svg><div></div></div><div class="months"></div><div class="ft" aria-live="polite"></div>
<div class="keys"><button data-k="ArrowLeft" aria-label="前の日">←</button><button data-k="ArrowRight" aria-label="次の日">→</button><button data-k="p">前の月</button><button data-k="n">次の月</button><button data-k="P">前の年</button><button data-k="N">次の年</button><button data-k="t">今日</button><button data-k="Enter">拡大 / 年</button></div>
</div>
<p class="cap">これはブラウザ用に書き直した見本です。枠の中をクリックすると、本物と同じキーで動かせます。</p>

<section id="install"><h2>インストール</h2><div>
<p>お使いのパソコンに合うコマンドを、ターミナルに貼り付けて実行します。ほかに入れるものはありません。</p>
<h3>Homebrew（Mac と Linux）</h3>
<p><a href="https://brew.sh/ja/">Homebrew</a> をお使いなら、これだけで入ります。Mac は macOS 15 以降が必要です。</p>
<pre><code>brew install mktoho12/tap/koyomi</code></pre>
<p><code>koyomi</code> で起動します。新しい版にするときは <code>brew upgrade koyomi</code>、消すときは <code>brew uninstall koyomi</code> です。</p>
<h3>Scoop（Windows）</h3>
<p><a href="https://scoop.sh/">Scoop</a> をお使いなら、PowerShell でこの2行を実行します。</p>
<pre><code>scoop bucket add mktoho12 https://github.com/mktoho12/scoop-bucket
scoop install mktoho12/koyomi</code></pre>
<p><code>koyomi</code> で起動します。新しい版にするときは <code>scoop update</code> のあとに <code>scoop update koyomi</code>、消すときは <code>scoop uninstall koyomi</code> です。</p>
<p>どちらもお使いでなければ、下から選んでください。</p>
<h3>Mac（Apple シリコン、macOS 15 以降）</h3>
<pre><code>mkdir -p ~/.local/bin
curl -fsSL https://github.com/mktoho12/koyomi/releases/latest/download/koyomi-macos-arm64.tar.gz | tar xz -C ~/.local/bin koyomi</code></pre>
<h3>Mac（Intel、macOS 15 以降）</h3>
<pre><code>mkdir -p ~/.local/bin
curl -fsSL https://github.com/mktoho12/koyomi/releases/latest/download/koyomi-macos-x64.tar.gz | tar xz -C ~/.local/bin koyomi</code></pre>
<h3>Windows（10 / 11）</h3>
<p>PowerShell に貼り付けます。最後の行で起動します。</p>
<pre><code>$d = "$env:LOCALAPPDATA\\Programs\\koyomi"
mkdir -Force $d | Out-Null
curl.exe -fsSL -o "$d\\koyomi.zip" https://github.com/mktoho12/koyomi/releases/latest/download/koyomi-windows-x64.zip
tar.exe -xf "$d\\koyomi.zip" -C $d koyomi.exe
&amp; "$d\\koyomi.exe"</code></pre>
<p class="note">「VCRUNTIME140.dll が見つからない」と出たときは、Microsoft の <a href="https://aka.ms/vs/17/release/vc_redist.x64.exe">Visual C++ 再頒布可能パッケージ</a>を入れると動きます。</p>
<h3>Linux（Intel / AMD）</h3>
<pre><code>mkdir -p ~/.local/bin
curl -fsSL https://github.com/mktoho12/koyomi/releases/latest/download/koyomi-linux-x64.tar.gz | tar xz -C ~/.local/bin koyomi</code></pre>
<h3>Linux（arm64。Raspberry Pi など）</h3>
<pre><code>mkdir -p ~/.local/bin
curl -fsSL https://github.com/mktoho12/koyomi/releases/latest/download/koyomi-linux-arm64.tar.gz | tar xz -C ~/.local/bin koyomi</code></pre>
<h3>起動する（Mac と Linux）</h3>
<pre><code>~/.local/bin/koyomi</code></pre>
<p><code>~/.local/bin</code> にパスが通っていれば、<code>koyomi</code> だけで起動します。終わるときは <kbd>q</kbd> を押します。</p>
<h3>消す</h3>
<p>Homebrew を使わずに入れた Mac と Linux では、ファイルを1つ消せば終わりです。</p>
<pre><code>rm ~/.local/bin/koyomi</code></pre>
<p>Scoop を使わずに入れた Windows では、フォルダごと消します。</p>
<pre><code>Remove-Item -Recurse "$env:LOCALAPPDATA\\Programs\\koyomi"</code></pre>
<p class="note">ファイルは <a href="https://github.com/mktoho12/koyomi/releases/latest">GitHub のリリースページ</a>からも取れます。</p>
</div></section>

<section id="usage"><h2>使い方</h2><div>
<table>
<tr><th><kbd>←</kbd> <kbd>→</kbd></th><td>前の日、次の日（<kbd>h</kbd> <kbd>l</kbd> でも同じ）</td></tr>
<tr><th><kbd>↑</kbd> <kbd>↓</kbd></th><td>前の週、次の週（<kbd>k</kbd> <kbd>j</kbd> でも同じ）</td></tr>
<tr><th><kbd>n</kbd> <kbd>p</kbd></th><td>次の月、前の月（<kbd>PageDown</kbd> <kbd>PageUp</kbd> でも同じ）</td></tr>
<tr><th><kbd>N</kbd> <kbd>P</kbd></th><td>次の年、前の年（大文字なので、<kbd>Shift</kbd> と一緒に押します）</td></tr>
<tr><th><kbd>Enter</kbd></th><td>1か月の拡大表示と、年の表示の切り替え（<kbd>Space</kbd> でも同じ）</td></tr>
<tr><th><kbd>t</kbd></th><td>今日に戻ります</td></tr>
<tr><th><kbd>q</kbd></th><td>終了（<kbd>Esc</kbd> でも同じ）</td></tr>
<tr><th>クリック</th><td>その月の1日を選びます</td></tr>
</table>
<p>ターミナルで <code>koyomi --help</code> と打つと、キーの一覧が出ます。版の番号は <code>koyomi --version</code> で見られます。</p>
<h3>表示する言語</h3>
<p>パソコンの言語に合わせて、日本語か英語で表示します。<code>koyomi --lang ja</code> や <code>koyomi --lang en</code> で選ぶこともできます。</p>
<h3>12か月が並ばないとき</h3>
<p>年の表示には、横95文字、縦30行以上の画面が必要です。横101文字、縦36行以上あれば、月ごとの枠も付きます。画面が足りないときは、自動で1か月の表示になります。</p>
<h3>下に出る情報</h3>
<p>選んだ日の曜日、祝日の名前、今日からの日数が出ます。</p>
<h3>使える年と、祝日の確かさ</h3>
<p>2022年から2099年まで使えます。祝日は、いまの法律の決まりから計算しています。</p>
<p>春分の日と秋分の日は、前の年の2月に正式に決まります。それより先の年では、選ぶと「（予測）」と出ます。法律が変わったときは、プログラムの修正が必要です。</p>
</div></section>

<section><h2>作り方</h2><div>
<p>日付の計算、画面、キー操作、テストの順に、実際のコードを見ながら説明しています。</p>
<p><a href="making/">Blood でカレンダーを作る</a></p>
</div></section>
</main>'''
(O/'index.html').write_text(page('koyomi: ターミナルで開く、1年のカレンダー','1年を1画面に並べるターミナル用カレンダー。Blood で書いた小さなプログラムの、インストール方法と使い方です','', '',index,'<script src="demo.js"></script>\n'))
R_='https://github.com/mktoho12/koyomi/releases/latest'
def unix(n): return f'''<pre><code>mkdir -p ~/.local/bin
curl -fsSL {R_}/download/koyomi-{n}.tar.gz | tar xz -C ~/.local/bin koyomi</code></pre>'''
index_en=f'''<main>
<div class="lead"><h1>A year at a glance, in your terminal</h1>
<p>koyomi puts all twelve months on one screen, with Sundays and Japanese public holidays in red. It is a small program written in Blood, a new programming language. <span lang="ja">Koyomi</span> means “calendar” in Japanese.</p></div>
<div class="term" id="demo" tabindex="0" role="group" aria-label="Browser version of the calendar. Arrow keys move by day, n and p by month, N and P by year">
<div class="hd"><svg viewBox="0 0 15 6" preserveAspectRatio="none" aria-hidden="true"></svg><div></div></div><div class="months"></div><div class="ft" aria-live="polite"></div>
<div class="keys"><button data-k="ArrowLeft" aria-label="Previous day">←</button><button data-k="ArrowRight" aria-label="Next day">→</button><button data-k="p">Prev month</button><button data-k="n">Next month</button><button data-k="P">Prev year</button><button data-k="N">Next year</button><button data-k="t">Today</button><button data-k="Enter">Zoom / year</button></div>
</div>
<p class="cap">This is a copy rewritten for the browser. Click inside it, then use the same keys as the real one.</p>

<section id="install"><h2>Install</h2><div>
<p>Pick the command for your computer and run it in a terminal.</p>
<h3>Homebrew (Mac and Linux)</h3>
<p>If you use <a href="https://brew.sh/">Homebrew</a>, this is all you need. On a Mac, koyomi needs macOS 15 or later.</p>
<pre><code>brew install mktoho12/tap/koyomi</code></pre>
<p>Start it with <code>koyomi</code>. Update with <code>brew upgrade koyomi</code>, and remove it with <code>brew uninstall koyomi</code>.</p>
<h3>Scoop (Windows)</h3>
<p>If you use <a href="https://scoop.sh/">Scoop</a>, run these two lines in PowerShell.</p>
<pre><code>scoop bucket add mktoho12 https://github.com/mktoho12/scoop-bucket
scoop install mktoho12/koyomi</code></pre>
<p>Start it with <code>koyomi</code>. Update with <code>scoop update</code> and then <code>scoop update koyomi</code>, and remove it with <code>scoop uninstall koyomi</code>.</p>
<p>If you use neither, choose from the commands below.</p>
<h3>Mac (Apple silicon, macOS 15 or later)</h3>
{unix('macos-arm64')}
<h3>Mac (Intel, macOS 15 or later)</h3>
{unix('macos-x64')}
<h3>Windows (10 / 11)</h3>
<p>Paste this into PowerShell. The last line starts koyomi.</p>
<pre><code>$d = "$env:LOCALAPPDATA\\Programs\\koyomi"
mkdir -Force $d | Out-Null
curl.exe -fsSL -o "$d\\koyomi.zip" {R_}/download/koyomi-windows-x64.zip
tar.exe -xf "$d\\koyomi.zip" -C $d koyomi.exe
&amp; "$d\\koyomi.exe"</code></pre>
<p class="note">If Windows says VCRUNTIME140.dll was not found, install Microsoft’s <a href="https://aka.ms/vs/17/release/vc_redist.x64.exe">Visual C++ Redistributable</a>.</p>
<h3>Linux (Intel / AMD)</h3>
{unix('linux-x64')}
<h3>Linux (arm64, such as Raspberry Pi)</h3>
{unix('linux-arm64')}
<h3>Start it (Mac and Linux)</h3>
<pre><code>~/.local/bin/koyomi</code></pre>
<p>If <code>~/.local/bin</code> is on your PATH, <code>koyomi</code> is enough. Press <kbd>q</kbd> to quit.</p>
<h3>Remove it</h3>
<p>If you installed without Homebrew on Mac or Linux, delete one file.</p>
<pre><code>rm ~/.local/bin/koyomi</code></pre>
<p>If you installed without Scoop on Windows, delete the folder.</p>
<pre><code>Remove-Item -Recurse "$env:LOCALAPPDATA\\Programs\\koyomi"</code></pre>
<p class="note">You can also download the files from the <a href="{R_}">GitHub release page</a>.</p>
</div></section>

<section id="usage"><h2>Usage</h2><div>
<table>
<tr><th><kbd>←</kbd> <kbd>→</kbd></th><td>Previous or next day (also <kbd>h</kbd> <kbd>l</kbd>)</td></tr>
<tr><th><kbd>↑</kbd> <kbd>↓</kbd></th><td>Previous or next week (also <kbd>k</kbd> <kbd>j</kbd>)</td></tr>
<tr><th><kbd>n</kbd> <kbd>p</kbd></th><td>Next or previous month (also <kbd>PageDown</kbd> <kbd>PageUp</kbd>)</td></tr>
<tr><th><kbd>N</kbd> <kbd>P</kbd></th><td>Next or previous year (capital letters, so hold <kbd>Shift</kbd>)</td></tr>
<tr><th><kbd>Enter</kbd></th><td>Switch between one month and the whole year (also <kbd>Space</kbd>)</td></tr>
<tr><th><kbd>t</kbd></th><td>Back to today</td></tr>
<tr><th><kbd>q</kbd></th><td>Quit (also <kbd>Esc</kbd>)</td></tr>
<tr><th>Click</th><td>Select the first day of that month</td></tr>
</table>
<p>Run <code>koyomi --help</code> to see the keys in your terminal, and <code>koyomi --version</code> to see the version.</p>
<h3>Language</h3>
<p>koyomi follows your system language: Japanese if it is set to Japanese, English otherwise. To choose, run <code>koyomi --lang en</code> or <code>koyomi --lang ja</code>. The English display needs no Japanese font.</p>
<h3>If you don’t see twelve months</h3>
<p>The year view needs a terminal at least 95 columns wide and 30 rows tall. From 101 by 36, each month also gets a frame. In a smaller terminal, koyomi shows one month instead.</p>
<h3>Holidays and supported years</h3>
<p>koyomi covers 2022 to 2099. Holidays are calculated from current Japanese law, including substitute holidays.</p>
<p>The dates of Vernal and Autumnal Equinox Day become official in February of the year before. For later years, koyomi marks them “(estimate)” when you select them. If the law changes, koyomi will need an update.</p>
<h3>What the header says</h3>
<p>“Reiwa 9” is 2027 in the Japanese calendar, which counts years by imperial era. Next to it is the animal of the year in the Japanese zodiac. “Holidays: Japan” is a reminder that the days in red are Japanese holidays, not those of your country.</p>
</div></section>

<section><h2>Source code</h2><div>
<p>The code is on <a href="https://github.com/mktoho12/koyomi">GitHub</a> under the MIT license. There is also an article on <a href="../making/" hreflang="ja">how it was made</a>, in Japanese.</p>
</div></section>
</main>'''
(O/'en').mkdir(exist_ok=True)
(O/'en/index.html').write_text(page('koyomi: a year at a glance, in your terminal','A terminal calendar that shows the whole year on one screen, with Japanese public holidays. For Mac, Windows and Linux','en/','../',index_en,'<script src="../demo.js"></script>\n','en'))
dstyle=fn(main,'fn day_style('); upd=fn(main,'fn update('); test1=fn(dates,'test "2027 matches'); test2=fn(dates,'test "moving'); hol=fn(dates,'pub fn holiday('); eq=fn(dates,'fn equinox('); 
week=html.escape('''v.rich { mut v =>
    for w in 0..7u64 {
        let cell = week * 7 + w
        if cell >= lead && cell < lead + days {
            let d = std.time.add_days(first, (cell - lead).to_i64())
            v.span(pad2(cell - lead + 1), day_style(s, d))
        } else {
            v.span("  ")
        }
        if w < 6 { v.span(" ") }
    }
}''',quote=False)
making=f'''<main>
<div class="lead"><h1>Blood でカレンダーを作る</h1>
<p>koyomi の作りを、実際のコードを見ながら順に説明します。使った Blood は 0.0.28 です。互換性の保証がないごく初期の版なので、新しい版では書き方が変わっているかもしれません。</p></div>

<section><h2>全体の形</h2><div>
<p>ファイルは3つに分けました。<code>dates.blood</code> が日付と祝日の計算、<code>lang.blood</code> が日本語と英語の文章、<code>main.blood</code> が画面と操作を受け持ちます。</p>
<p>画面には、Blood 公式の <code>tui</code> を使います。中心になるのは、次の3つの関数です。</p>
<ul><li><code>draw</code>: 今の状態から、画面全体を描きます</li><li><code>on_key</code>: キーが押されたら、状態を変えます</li><li><code>update</code>: クリックなどの知らせを受けて、状態を変えます</li></ul>
<p>「前の画面のどこを書き換えるか」は、考えなくて大丈夫です。毎回すべてを描けば、変わったところは <code>tui</code> が見つけてくれます。</p>
</div></section>

<section><h2>準備</h2><div>
<pre><code>blood new koyomi
cd koyomi</code></pre>
<p><code>package.blood</code> に、使うライブラリを書きます。</p>
<pre><code>{html.escape(pkg.rstrip(),quote=False)}</code></pre>
<p>書いたら、次のコマンドで取り込みます。</p>
<pre><code>blood pkg lock</code></pre>
<p><code>caps</code> は、ライブラリに許す機能の一覧です。<code>.Env</code> は環境変数のことで、ファイルや通信は許していません。</p>
</div></section>

<section><h2>日付を計算する</h2><div>
<p>曜日や月の日数は、標準ライブラリの <code>std.time</code> が計算してくれます。自分で書いたのは、祝日の決まりです。</p>
<p>「元日は1月1日」「成人の日は1月の第2月曜」のような決まりは、そのまま条件に書けます。少し難しいのは、次の3つです。</p>
<ul><li>春分の日と秋分の日は、太陽の動きで決まるので、近似式で求めます。</li><li>祝日が日曜に重なると、そのあと最初の「祝日でない日」が振替休日になります。</li><li>前後を祝日に挟まれた日は、国民の休日になります。</li></ul>
<pre><code>{eq}</code></pre>
<p>あとの2つは、前後の日を調べて判断します。</p>
<pre><code>{hol}</code></pre>
<p>結果は、内閣府の CSV（2022〜2027年の108件）と、Python の <code>holidays</code> ライブラリ（2022〜2099年の1,395件）と照合して、日付がすべて一致しました。</p>
</div></section>

<section><h2>画面を描く</h2><div>
<p><code>v.row</code> で横に、<code>v.col</code> で縦に並べます。1週間は <code>v.rich</code> の1行で、日ごとに色を変えています。<code>lead</code> は、1日より前にある空きマスの数です。</p>
<pre><code>{week}</code></pre>
<p>色は、選んだ日、今日、それ以外の順に決めます。</p>
<pre><code>{dstyle}</code></pre>
<p>画面の大きさは <code>v.width()</code> と <code>v.height()</code> でわかります。12か月が入らなければ、1か月だけを描きます。</p>
</div></section>

<section><h2>操作を受け取る</h2><div>
<p>月の枠には <code>v.on_click(.PickMonth(index))</code> を付けました。クリックすると、<code>update</code> に知らせが届きます。</p>
<pre><code>{upd}</code></pre>
<p><code>.Redraw</code> を返すと画面を描き直し、<code>.Quit</code> を返すと終了します。</p>
</div></section>

<section><h2>テストする</h2><div>
<p>日付の計算は、答えがわかっている年で確かめます。</p>
<pre><code>{test1}</code></pre>
<p>「どう動かしても、使える年の外に出ない」は、日付と移動量をランダムに作って確かめます。</p>
<pre><code>{test2}</code></pre>
<p>画面も、<code>tui.TestApp</code> に描けばターミナルなしでテストできます。110×40 なら12か月、80×24 なら1か月が出ることを確かめています。キーを押したときの動きも同じように確かめられます。</p>
<pre><code>blood test</code></pre>
</div></section>

<section id="build"><h2>自分で作る</h2><div>
<p>コードを変えて試したいときは、手元で作れます。clang（16以上）と Blood が必要です。Ubuntu や Debian では、次のようにします。</p>
<pre><code>sudo apt install clang lld
curl -fsSL https://blood-lang.org/install.sh | sh -s -- --version 0.0.28
export PATH="$HOME/.blood/bin:$PATH"

git clone https://github.com/mktoho12/koyomi
cd koyomi
blood run</code></pre>
<p>1つの実行ファイルにするには、次のコマンドを使います。</p>
<pre><code>blood build koyomi.main -o my-koyomi</code></pre>
<p>Blood を消すときは、次のコマンドを使います。</p>
<pre><code>chmod -R u+w ~/.blood
rm -rf ~/.blood ~/.cache/blood</code></pre>
<p>配布している実行ファイルは、GitHub Actions で作っています。Linux 用は、必要なものをすべて中に入れる「静的リンク」にしたので、Linux の種類を選びません。</p>
</div></section>

<section><h2>つまずいたところ</h2><div>
<ul>
<li><code>let mut</code> はなくなっていました。<code>let</code> だけで、あとから値を変えられます。</li>
<li><code>tui</code> の説明書の例は <code>tui</code> だけを依存に書いていますが、<code>terminal</code> と <code>ui.tokens</code> を直接使うなら、それも書く必要がありました。</li>
<li>月と日は専用の型で、そのままでは文字に埋め込めません。<code>d.month.to_u64()</code> のように、数に直してから使います。</li>
<li>Windows では、背景が真っ青になることがありました。起動のしかたによって、<code>tui</code> が「16色しか出せない端末」と判断するためです。Windows ではフルカラーを指定して直しました。</li>
</ul>
<p>最初の3つは <code>blood check</code> が、場所と理由を示して教えてくれました。</p>
<p><a href="https://github.com/mktoho12/koyomi">全部のコード（GitHub）</a></p>
</div></section>
</main>'''
(O/'making/index.html').write_text(page('Blood でカレンダーを作る | koyomi','ターミナル用カレンダー koyomi の作り方。日付の計算、画面、操作、テストを、実際のコードを見ながら説明します','making/','../',making))
(O/'icon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="4" fill="#0f1219"/><path d="M8 6h16v14H14v3h10v4H8V16h10v-6H8z" fill="#f4c95d"/></svg>\n')
(O/'.nojekyll').write_text('')
