# 文字分解 Moji Bunkai（Illustrator プラグイン）

テキストを **文字・行・スペース・結合部（濁点や偏旁などのパーツ）** 単位に分解する
Illustrator 用パネルです。テキストのまま／オブジェクト化を選べます。

対応：Illustrator CC 2019（23.0）以降。macOS / Windows。

## インストール

1. [Releases](../../releases) から最新の `MojiBunkai-<version>.zxp` をダウンロード。
2. 次のいずれかで導入（Mac / Windows 共通）：
   - **ZXP Installer**（aescripts、無料）に `.zxp` をドラッグ＆ドロップ
   - **Anastasiy's Extension Manager** で開く
3. Illustrator を再起動 → **ウィンドウ ＞ エクステンション ＞ 文字分解 Moji Bunkai**。

初回起動時に **Activation key** の入力を求められます。入力して認証すると使えるようになります
（一度認証すれば以後オフラインでも動作）。

## 使い方

1. 選択ツールでテキストオブジェクトを選択（複数可）。
   ※文字ツールで編集中は実行できません（Esc で編集を終了）。
2. パネル左上の**モードアイコンをクリック**して分解方法を切り替え。
   - クリック：次へ ／ Shift＋クリック・右クリック：前へ ／ アイコン下のドットで現在位置
   - 文字ごと → 行ごと → 行間ごと → スペースごと → 行・スペースごと → 結合部ごと → 分解なし
3. **出力**（テキスト／オブジェクト）と必要なオプションを選び、**分解**。
4. 結果は元テキストの直上に作成されます。

**縦横切替**（パネル左下のボタン）：選択中のテキストの縦書き／横書きを切り替えます。
横書きが混ざっていれば全部を縦書きに、すべて縦書きなら横書きにします。ポイント文字は位置（中心）を保ったまま切り替わります。

### 分解モード

| モード | 内容 |
|---|---|
| 文字ごと | 1文字ずつ（濁点付き・異体字・絵文字も1文字として扱う） |
| 行ごと | 改行・折り返しごと |
| 行間ごと | 空行や広い行間でブロックに分ける（詰まった行は 1 つにまとめる） |
| スペースごと | スペース（全角/タブ含む）と改行で区切る |
| 行・スペースごと | 単語に分け、行ごとのグループにまとめる |
| 結合部ごと | 離れたパーツ（濁点・偏・旁など）をパスに分解 |
| 分解なし | オブジェクト化のみ |

### アップデート

新しいバージョンが出ると、パネル上部に「○○ が利用できます ［インストール］」が表示されます。
［インストール］で更新できます（✕で閉じても、更新がある限り次回起動時に再表示）。
パネルメニュー（≡）→「最新バージョンを確認」で手動確認も可能です。

---

# Annalist（自動タイムトラッカー）

Adobe CC 各アプリ（Premiere Pro / After Effects / Photoshop / Illustrator / InDesign / InCopy / Audition / Animate / Media Encoder）と
Blender の作業時間を、プロジェクトファイル単位で自動計測します。

## ダウンロード

[Releases](../../releases) のうち、タグが **`annalist-v<version>`** のものを開きます。

| ファイル | 用途 |
|---|---|
| `Annalist-<version>.zip` | **まずはこれ**。展開して `install-mac.command`（Mac）／`install-windows.bat`（Windows）を実行。Photoshop 版・Blender 版も同梱 |
| `Annalist-Photoshop-<version>.ccx` | Photoshop 版（UXP・Apple Silicon ネイティブ対応）単体。ダブルクリックで Creative Cloud がインストール |
| `annalist_blender-<version>.zip` | Blender 版単体（3.0 以降。4.2 以降は［機能拡張］→［ディスクからインストール］） |

## アップデート

- Adobe パネル・Photoshop 版：新しい版が出るとパネル上部に通知 →［インストール］
- Blender（4.2 以降）：［プリファレンス］→［機能拡張］→［リポジトリ］→［＋］→［リモートリポジトリを追加］に
  `https://raw.githubusercontent.com/testtbro/moji-bunkai-dist/main/annalist/blender/index.json` を登録すると、Blender の画面から更新できます

