# koyomi

ターミナルで開く、1年のカレンダー。プログラミング言語 [Blood](https://blood-lang.org) で書いた

**https://koyomi.mktoho.dev/** （インストール、使い方、作り方）

![koyomi の画面](docs/og.png)

## 動かす

Blood 0.0.28 と clang 16 以上が必要。Linux（x86-64）で動作を確かめている

```sh
git clone https://github.com/mktoho12/koyomi
cd koyomi
blood run
```

終了は `q`

## 構成

```
dates.blood   日付と祝日の計算
main.blood    画面と操作
docs/         ウェブサイト（GitHub Pages）
```

`blood test` でテストを実行する

祝日は、いまの法律の決まりから計算している（2022〜2099年）。先の年の春分の日と秋分の日は予測

## ライセンス

MIT
