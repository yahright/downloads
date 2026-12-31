---
layout: default
title: OreCam
---

# OreCam

## macOS 版 0.7.1

Apple Silicon 搭載の Mac（macOS 13 以降）向けです。Developer ID 署名済みで、Apple の公証を取得しています。

**[DMG をダウンロード](https://github.com/yahright/downloads/releases/download/orecam-v0.7.1/OreCam-0.7.1.dmg)** · [SHA-256](https://github.com/yahright/downloads/releases/download/orecam-v0.7.1/OreCam-0.7.1.dmg.sha256)

DMG を開き、OreCam を「アプリケーション」にドラッグしてください。AppCat からは「OreCam」を検索してインストールできます。初回は macOS の画面収録と、マイクを使う場合はマイクのアクセスを許可してください。

### 録画パネルの使い方

録画する対象をアイコンで選び、右端の ● で録画を始めます。選択中の対象をもう一度押すと、画面やウィンドウを選び直せます。マウスの強調、カメラの重ね表示、描画、画質、録画一覧、設定は「…」にあります。左端の「⠿」をつかむか、ボタンの上から押したまま動かすと、パネルを移動できます。

### 会議で自分の声も録るには

1. 録画画面で「PC音」と「マイク」を両方オンにします。マイクの初期設定はオフです。横の ▾ を押すと、録画前に機器を切り替えられます。スピーカーの変更は Mac 全体に反映されます。
2. 録画前からメーターが自動で動きます。相手の声や再生音で「PC音」、自分の声で「マイク」のボタン下のメーターが動くことを確認してください。
3. 相手と自分の声を一緒に再生するにはマイク横の ▾ で「PC音と1トラックにミックス」を選びます。別トラックで保存すると、プレーヤーによっては片方しか聞こえません。

録画前の音声は保存されません。待機中にウィンドウを閉じるか最小化すると計測が止まり、再表示すると再開します。

録画中にマイクが切断されたときや、8秒以上まったく音が入らないときは警告を出します。メーターは、メニューバーの「メインウィンドウを表示」で確認できます。マイクのメーターが赤く点灯し続けるときは、録画前に「…」を開き、「−」「＋」でマイクの音量を調整してください。

### 時刻を決めて録画するには

1. 時計ボタンを押し、開始（すぐ・時刻・X分後）と終了（手動・時刻・X分間録画）を選びます。
2. 開始を指定したときは「予約する」を押します。領域録画は、範囲を選んで ● を押すと待機に入ります。
3. 待機中は OreCam を起動したままにしてください。ウィンドウは閉じて構いません。ふたを閉じるなどして Mac がスリープしている間は、録画を開始できません。

録画中も、小さなバーや OreCam のウィンドウの時計ボタンから、終了の時刻や分数を設定・変更・解除できます。「終了後」では、OreCam の終了、スリープ、シャットダウンを選べます。タイマーで終わったときだけ、60秒のカウントダウンの後に実行します。

### 録画中の操作

録画中は、経過時間・停止タイマー・一時停止・停止だけの小さなバーになります。時計を押すと、停止する時刻や分数を入力し、終了後の動作を選べます。領域録画では枠の右下の外側に出て、ドラッグで動かせます。設定の「録画開始時に最小化」がオンなら、領域録画以外ではバーを出さず、メニューバーから操作します。停止タイマーはメニューバーからも設定でき、静止画もメニューバーから撮れます。

### 録画を確認・共有するには

録画一覧で再生すると音量メーターが動き、録画に音が入っているかを確認できます。「共有…」で AirDrop やメールなどに送り、「フォルダを開く」で保存先を Finder に表示できます。

[アプリの ZIP](https://github.com/yahright/downloads/releases/download/orecam-v0.7.1/OreCam-0.7.1-macos-arm64.zip) · [SHA-256](https://github.com/yahright/downloads/releases/download/orecam-v0.7.1/OreCam-0.7.1-macos-arm64.zip.sha256) · [リリースノート](https://github.com/yahright/downloads/releases/tag/orecam-v0.7.1) · [ダウンロード情報 JSON](latest-macos.json)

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
