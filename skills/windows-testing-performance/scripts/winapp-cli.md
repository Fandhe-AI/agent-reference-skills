# winapp-cli

`winapp` CLI によるパッケージ ID デバッグと UI Automation 操作のコマンド集。

## 未パッケージビルドにパッケージ ID を付与して起動

```powershell
# ビルドフォルダ全体をルーズレイアウトパッケージとして登録し、そのまま起動
winapp run .\build\Debug

# 登録のみ行い起動しない（IDE 側から AUMID/エイリアス経由で起動する場合）
winapp run .\build\Debug --no-launch

# コンソールアプリは自動で実行エイリアス起動（stdin/stdout は端末に残る）。AUMID 起動を強制する場合
winapp run .\build\Debug --without-alias

# ウィンドウアプリでも実行エイリアス起動を強制
winapp run .\build\Debug --with-alias

# worktree ごとに別のパッケージ ID を付与（エイリアス名は run が表示する名前を使う）
winapp run . --unique-identity --no-launch --json

# OutputDebugString とファーストチャンス例外をインラインでキャプチャ
winapp run .\build\Debug --debug-output
```

## 単一 exe にパッケージ ID を付与（スパースパッケージ）

```powershell
winapp create-debug-identity .\bin\Debug\myapp.exe
.\bin\Debug\myapp.exe
```

ID は起動パスではなく exe 自体に紐づくため、ターミナル・IDE F5・スクリプトいずれの起動方法でも有効。

## UI Automation（`winapp ui`）: 検査・検索

```bash
# UI ツリーの検査
winapp ui inspect -a notepad

# 要素の検索
winapp ui search Button -a notepad

# ウィンドウの HWND を列挙
winapp ui list-windows -a Terminal
```

```powershell
# 型とクラス名で絞り込んで検索
winapp ui search "Welcome to MyApp" -a myapp --root MailRow --type Text --class-name TextBlock
```

## `winapp ui`: 操作・値

```bash
# 要素の呼び出し（UIA パターン経由。マウス操作ではない）
winapp ui invoke Close -a notepad

# 値の書き込みと読み取り
winapp ui set-value txt-textbox-a4b1 "Hello world" -a notepad
winapp ui get-value SearchBox -a myapp                      # read TextBox content
```

## `winapp ui`: 入力注入

実際の OS 入力を送るため、ロックされていない対話デスクトップで対象を前面にする必要がある。座標指定は画面上のその位置に入力される。

```bash
winapp ui click "Column1" -a myapp                      # single click by text search
winapp ui drag itm-card-9f8e itm-slot-2c1a -a myapp           # reorder: card center → slot center
winapp ui send-keys "ctrl+a delete" -a myapp                   # select all, then delete
```

`send-keys` の既定の `post-message` は WinUI 3 / UWP のコントロールに届かない。`--via send-input` を使う。`--allow-system-keys` は OS 全体に効くショートカットを許可するため、必要な場合だけ付ける。

## `winapp ui`: 撮影・録画

出力には画面の内容がそのまま残るため、機密情報として扱う。

```bash
# スクリーンショット取得
winapp ui screenshot -a notepad

# Record for 10 seconds
winapp ui record -a myapp --duration-sec 10 --fps 15 --output demo.mp4
```

## `winapp ui`: 待機・CI

Adapted (not in the official docs): 途中の失敗で止まるように `Assert-ExitCode` を追加。PowerShell はネイティブコマンドが非ゼロで終了しても続行するため、公式例のままでは後続の成功で失敗が隠れる。

```powershell
function Assert-ExitCode([string]$Step) {
    if ($LASTEXITCODE -ne 0) { throw "$Step failed with exit code $LASTEXITCODE" }
}

# Launch
$app = winapp run .\build-output --detach --json | ConvertFrom-Json
Assert-ExitCode "Launch"

# Verify app loaded
winapp ui wait-for "Main Page" -a $app.ProcessId -t 30000
Assert-ExitCode "Wait for main page"

# Interact and assert
winapp ui invoke "Add Item" -a $app.ProcessId
Assert-ExitCode "Add item"
winapp ui set-value "Item Name" "Test Item" -a $app.ProcessId
Assert-ExitCode "Set item name"
winapp ui invoke "Save" -a $app.ProcessId
Assert-ExitCode "Save"
winapp ui wait-for "Test Item" -a $app.ProcessId -t 5000              # assert item appeared in list
Assert-ExitCode "Wait for item"
```

`wait-for` は一致で exit 0、タイムアウトで exit 1。PowerShell では `&&` ではなく `;` でコマンドを連結する（`&&` はネイティブ CLI の stderr 出力や ANSI エスケープで固まることがある）。

## `winapp ui`: 並行実行

```powershell
$env:WINAPP_UI_WORKFLOW_ID = [guid]::NewGuid().ToString()

winapp ui invoke File -a notepad
winapp ui click "Save As..." -a notepad
winapp ui set-value txt-filename-a1b2 "notes.txt" -a notepad
winapp ui yield                      # done — a waiting workflow starts now, not in four seconds
```
