---
layout: default
title: OreCam
---

# OreCam

## macOS 版 0.3.2

Apple Silicon 搭載の Mac（macOS 13 以降）向けです。Developer ID 署名済みで、Apple の公証を取得しています。

**[DMG をダウンロード](https://github.com/yahright/downloads/releases/download/orecam-v0.3.2/OreCam-0.3.2.dmg)** · [SHA-256](https://github.com/yahright/downloads/releases/download/orecam-v0.3.2/OreCam-0.3.2.dmg.sha256)

DMG を開き、OreCam を「アプリケーション」にドラッグしてください。AppCat からは「OreCam」を検索してインストールできます。初回は macOS の画面収録と、マイクを使う場合はマイクのアクセスを許可してください。

### 会議で自分の声も録るには

1. 録画画面で「PC音」と「マイク」を両方オンにします。マイクの初期設定はオフです。機器名を押すと録画前に切り替えられます。スピーカーの変更は Mac 全体に反映されます。
2. 録画前からメーターが自動で動きます。相手の声や再生音で左の「PC音」、自分の声で右の「マイク」が動くことを確認してください。
3. 相手と自分の声を一緒に再生するには「音声をミックスする」を選びます。別トラックで保存すると、プレーヤーによっては片方しか聞こえません。

録画前の音声は保存されません。待機中にウィンドウを閉じるか最小化すると計測が止まり、再表示すると再開します。

録画中も、ミックス前の音量を左右のメーターで確認できます。マイクのメーターが赤く点灯し続けるときは、録画前にマイク名を押して音量を調整してください。

[アプリの ZIP](https://github.com/yahright/downloads/releases/download/orecam-v0.3.2/OreCam-0.3.2-macos-arm64.zip) · [SHA-256](https://github.com/yahright/downloads/releases/download/orecam-v0.3.2/OreCam-0.3.2-macos-arm64.zip.sha256) · [リリースノート](https://github.com/yahright/downloads/releases/tag/orecam-v0.3.2) · [ダウンロード情報 JSON](latest-macos.json)

## Windows 版 0.2.0 Preview

Windows 11 向けの録画アプリです。WPF の操作画面からディスプレイ、ウィンドウ、音声のみの録画を選び、開始・一時停止・再開・停止を操作できます。

### ダウンロード

| PC | ZIP | 検証用ファイル |
| --- | --- | --- |
| Intel・AMD (x64) | [x64 ZIP](https://github.com/yahright/downloads/releases/download/orecam-v0.2.0/OreCam-0.2.0-win-x64-portable.zip) | [SHA-256](https://github.com/yahright/downloads/releases/download/orecam-v0.2.0/OreCam-0.2.0-win-x64-portable.zip.sha256) |
| Arm (ARM64) | [ARM64 ZIP](https://github.com/yahright/downloads/releases/download/orecam-v0.2.0/OreCam-0.2.0-win-arm64-portable.zip) | [SHA-256](https://github.com/yahright/downloads/releases/download/orecam-v0.2.0/OreCam-0.2.0-win-arm64-portable.zip.sha256) |

ZIP を展開して `OreCam.exe` を起動してください。.NET Desktop Runtime と録画 CLI を同梱しています。実行ファイルは署名なしです。

[使い方](../../manual/OreCam/windows/) · [リリースノート](https://github.com/yahright/downloads/releases/tag/orecam-v0.2.0) · [ダウンロード情報 JSON](latest-windows.json)

### 以前のバージョン

[0.1.0 CLI Preview の配布ファイル](https://github.com/yahright/downloads/releases/tag/orecam-v0.1.0) · [CLI の使い方](../../manual/OreCam/)
