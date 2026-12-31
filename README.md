# koyomi

ターミナルで開く、1年のカレンダー。プログラミング言語 [Blood](https://blood-lang.org) で書きました

**https://koyomi.mktoho.dev/** （インストール、使い方、作り方）

![koyomi の画面](docs/og.png)

## 使う

Homebrew をお使いなら、次のコマンドで入ります。

```
brew install mktoho12/tap/koyomi
```

Windows で Scoop をお使いなら、次の2行です。

```
scoop bucket add mktoho12 https://github.com/mktoho12/scoop-bucket
scoop install mktoho12/koyomi
```

そのほかの場合も、[インストール方法](https://koyomi.mktoho.dev/#install)にあるコマンドを1つ実行すれば使えます。Mac（Apple シリコン、Intel）、Windows（x86-64）、Linux（x86-64、arm64）用があります

## 自分で作る

Blood 0.0.28 と clang 16 以上が必要です

```sh
git clone https://github.com/mktoho12/koyomi
cd koyomi
blood run
```

終了は `q` です

## 構成

```
dates.blood   日付と祝日の計算
main.blood    画面と操作
docs/         ウェブサイト（GitHub Pages）
scripts/      実行ファイルの起動テスト
licenses/     実行ファイルに含まれるもののライセンス
```

`blood test` でテストを実行できます。`v1.0.0` のようなタグを push すると、GitHub Actions が実行ファイルを作って公開します

祝日は、いまの法律の決まりから計算しています（2022〜2099年）。先の年の春分の日と秋分の日は予測です

## ライセンス

MIT
