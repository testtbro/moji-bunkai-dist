# リリース手順（GitHub Releases + 更新通知）

配布は **GitHub Releases** で行います。各バージョンのZXPは Release `v<version>` の
アセットとして公開し、更新通知は `mojibunkai/latest.json`（署名付き）が指し示します。
リポジトリ本体にはバイナリを残しません（履歴にのみ残ります）。

## 一度だけの設定

GitHub の **Settings → Environments → New environment** で `release` を作成し、
- **Required reviewers** にオーナー（自分）を追加して保存
- 同じ画面の **Environment secrets** に `ADMIN_TOKEN`（ライセンスサーバー Worker の管理トークン）を追加

リポジトリ全体の Secret（Settings → Secrets and variables → Actions）に `ADMIN_TOKEN` が残っていれば削除します。
これで、ワークフローはオーナーが承認した実行でしか管理トークンを使えません。

（WorkerのURLが変わったら **Variables** に `WORKER_URL` を追加して上書き。）

## 毎回のリリース（担当：Claude）

1. **ソース側**（`adobe-plugins`）でバージョンを上げ、署名・難読化ZXPをビルドし、
   このリポジトリへ `mojibunkai/MojiBunkai-<version>.zxp` を一時的にコミット/push
   （`illustrator/MojiBunkai/tools/release.sh <version>` が実行し、ZXP の SHA-256 を表示）。
2. **Actions → Publish update → Run workflow** に `version`（例 `1.3.0`）、`sha256`（手順1の値）、
   `notes` を入力して実行し、**オーナーが Review deployments → Approve で承認**。
   ワークフローが自動で：
   - ZXP の SHA-256 が入力値と一致することを確認
   - Release `v<version>` を作成し、ZXPをアセットとして添付
   - `latest.json` を **Releaseアセットのurl と SHA-256** で署名（Worker経由）してコミット
   - リポジトリ本体から一時ZXPを削除
3. 既存ユーザーには次回起動時に「<version> が利用できます」の通知が出ます。

`mojibunkai/config.json`（接続先URL）は署名付きです。URL を変えたときだけ、
実行時に `update_endpoints` にチェックを入れて再署名します（未チェックで URL が変わっていると停止します）。

## 配布URL

- ダウンロード：`https://github.com/testtbro/moji-bunkai-dist/releases`（各Releaseのアセット）
- 更新通知（プラグインが参照）：`https://raw.githubusercontent.com/testtbro/moji-bunkai-dist/main/mojibunkai/latest.json`

> 秘密鍵は Worker の中だけ、`ADMIN_TOKEN` は `release` 環境の Secret の中だけで、外に出ません。

---

# Annalist のリリース（Publish Annalist update）

Moji Bunkai と同じ仕組み・同じ `release` 環境（`ADMIN_TOKEN`）・同じ Worker を使います。違いは次のとおりです。

- 配布物は 3 つ（CEP 版 ZIP・Photoshop 版 `.ccx`・Blender 版 ZIP）。Release のタグは **`annalist-v<version>`**
  （Moji Bunkai の `v<version>` と衝突しない。Release は「Latest」にしない）
- 署名するマニフェストは 2 つ：`annalist/latest.json`（プロダクト `annalist`）と `annalist/photoshop/latest.json`（`annalist-ps`）
- Blender は署名の代わりに、Blender 拡張機能リポジトリの一覧 `annalist/blender/index.json`（アーカイブの SHA-256 入り）を生成

## 毎回のリリース（担当：Claude）

1. **ソース側**（`adobe-plugins` の `annalist/`）でバージョンを上げ、
   `npm run release -- --to <このリポジトリ>` を実行 → `annalist/` に 3 ファイルがコピーされ、SHA-256 が表示される。
   コミットして push
2. **Actions → Publish Annalist update → Run workflow** に `version`・`sha256_cep`・`sha256_ps`・`sha256_blender`・`notes` を入力して実行し、
   **オーナーが Review deployments → Approve で承認**。ワークフローが自動で：
   - 3 ファイルの SHA-256 が入力値と一致することを確認
   - Release `annalist-v<version>` を作成してアセットを添付し、配信されたファイルのハッシュも再確認
   - `latest.json` 2 つを Release アセットの URL と SHA-256 で署名（Worker 経由）
   - `annalist/blender/index.json` を生成（`.github/scripts/annalist_blender_index.py`）
   - コミットし、リポジトリ本体から 3 ファイルを削除
3. 既存ユーザーには次回起動時（以後 12 時間ごと）にパネルで通知されます

## 配布URL

- ダウンロード：`https://github.com/testtbro/moji-bunkai-dist/releases`（タグ `annalist-v*`）
- 更新通知：`.../main/annalist/latest.json`（CEP 版）、`.../main/annalist/photoshop/latest.json`（Photoshop 版）
- Blender リポジトリ：`https://raw.githubusercontent.com/testtbro/moji-bunkai-dist/main/annalist/blender/index.json`

