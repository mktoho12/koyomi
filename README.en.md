# koyomi

[日本語](README.md)

A terminal calendar that shows the whole year on one screen, with Japanese public holidays. Written in [Blood](https://blood-lang.org).

**https://koyomi.mktoho.dev/en/** (try it in your browser, install, usage)

![koyomi showing the twelve months of 2027](docs/og-en.png)

## Install

With Homebrew (Mac and Linux):

```
brew install mktoho12/tap/koyomi
```

With Scoop (Windows):

```
scoop bucket add mktoho12 https://github.com/mktoho12/scoop-bucket
scoop install mktoho12/koyomi
```

Without either, copy one command from the [install page](https://koyomi.mktoho.dev/en/#install). Builds are available for Mac (Apple silicon and Intel, macOS 15 or later), Windows (x86-64) and Linux (x86-64 and arm64).

koyomi follows your system language: Japanese if it is set to Japanese, English otherwise. To choose, run `koyomi --lang en` or `koyomi --lang ja`. Press `q` to quit.

## Holidays

Holidays are calculated from current Japanese law for 2022 to 2099, including substitute holidays. A monthly job compares them with the list published by the Cabinet Office of Japan. Equinox days in later years are estimates until the government announces them.

## Build from source

You need Blood 0.0.28 and clang 16 or later.

```sh
git clone https://github.com/mktoho12/koyomi
cd koyomi
blood run
```

Run the tests with `blood test`. Comments in the code are in Japanese.

## Verify a download

With the [GitHub CLI](https://cli.github.com/), you can check that a file was built from this repository (v1.1.0 or later).

```
gh attestation verify koyomi-macos-arm64.tar.gz -R mktoho12/koyomi
```

## Bugs

Please open an [issue](https://github.com/mktoho12/koyomi/issues). English is fine.

## License

MIT
