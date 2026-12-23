# install

データベース接続用 NuGet パッケージの導入コマンド集。出典は learn.microsoft.com の各 data-access ページ（en-us）。Package Manager Console のコマンドと dotnet CLI のコマンドは別物のため区別して記載。

## EF Core SQLite プロバイダーの追加（dotnet CLI）

```sh
dotnet add package Microsoft.EntityFrameworkCore.Sqlite
```

出典: Connect a WinUI app to a database（https://learn.microsoft.com/en-us/windows/apps/get-started/line-of-business/connect-to-a-database）。プロジェクトのディレクトリで実行する。EF Core の他プロバイダーも同じ形式で追加するが、パッケージ名は公式ページに SQLite 以外の記載がないため省略。

版を指定しないと最新の安定版（2026-12-24 時点で 11.0.1）が選ばれる。プロジェクトの .NET に合う版を選ぶ。

| EF Core の版 | 必要な .NET | サポート終了 |
| --- | --- | --- |
| 11.0.x | .NET 11 以降 | 2028-11-14 |
| 10.0.x | .NET 10 以降 | 2028-11-10 |
| 9.0.x / 8.0.x | .NET 8 以降 | 2026-11-10（終了済み） |

.NET 10 のプロジェクトでは 10.0.x を指定する（10.0.16 は 2026-12-24 時点の最新。同じ系列の最新の版に置き換える）。

Adapted (not in the official docs): 上の公式コマンドに、`dotnet package add` の公式ページにある `--version` を付けた形。

```sh
dotnet add package Microsoft.EntityFrameworkCore.Sqlite --version 10.0.16
```

出典:

- EF Core releases and planning（https://learn.microsoft.com/en-us/ef/core/what-is-new/ 、2026-12-24 取得）
- dotnet package add（https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-package-add 、2026-12-24 取得）
- NuGet: Microsoft.EntityFrameworkCore.Sqlite（https://www.nuget.org/packages/Microsoft.EntityFrameworkCore.Sqlite 、2026-12-24 取得）

## Microsoft.Data.Sqlite の追加（NuGet UI）

公式は CLI コマンドを示しておらず、Visual Studio の UI 手順のみ。

1. ソリューションを右クリックし、**Manage NuGet Packages for Solution** を選択
2. **Browse** タブで **Microsoft.Data.Sqlite** を検索し、プロジェクトの .NET に合う版をインストール
   - .NET 10 以降: 最新の安定版（11.0.x）
   - .NET 9 以前と .NET Framework: 10.0.x の最新版。11.0 の対象は `net10.0` のみのため、最新の安定版は入らない

Corrected: 公式の手順は「最新の安定版」とだけ書いている。版の条件は Breaking changes in EF Core 11（出典は下の節）と NuGet の対象フレームワークによる。

公式ページ SQLite data access（https://learn.microsoft.com/en-us/windows/apps/develop/data-access/sqlite-data-access）は Windows 同梱の SQLite を使う前提で説明している。ただし `Microsoft.Data.Sqlite` パッケージは標準で `SQLitePCLRaw.bundle_e_sqlite3` に依存し、SQLite ネイティブライブラリ（e_sqlite3）をアプリに同梱する。特定バージョンの SQLite を使う場合はライブラリをパッケージに含める。

### OS 同梱の `winsqlite3.dll` を使う場合

`Microsoft.Data.Sqlite` の代わりに `Microsoft.Data.Sqlite.Core` を参照する。SQLite 側のパッケージは版で異なる。

**11.0 以降**（.NET 10 以降のプロジェクト）: `SQLitePCLRaw.provider.winsqlite3` の 3.x を併せて参照し、SQLite を使う前に provider を設定する。

Adapted (not in the official docs): Custom SQLite versions の `sqlite3` provider の導入コマンドから `SQLitePCLRaw.core` の行を省き、provider 名を `winsqlite3` へ置き換えた形。
```sh
dotnet add package Microsoft.Data.Sqlite.Core
dotnet add package SQLitePCLRaw.provider.winsqlite3
```

csproj に直接書く場合の公式の記述（`3.x.x` はプレースホルダーのため、実際の 3.x の版に置き換える）:

```xml
<PackageReference Include="SQLitePCLRaw.provider.winsqlite3" Version="3.x.x" />
```

```csharp
// For winsqlite3
static void Init()
{
    SQLitePCL.raw.SetProvider(new SQLitePCL.SQLite3Provider_winsqlite3());
}
```

`Microsoft.Data.Sqlite.Core` 11.0 も対象は `net10.0` のみ（10.0 までは `netstandard2.0` でも参照可能）。

**10.0.x にとどまる場合**（SQLitePCLRaw 2.x 系に依存）: `SQLitePCLRaw.bundle_winsqlite3` を併せて参照する従来の構成。この bundle は更新終了（最終版 2.1.11）で、`SQLitePCLRaw.Core` 3.x と併せて直接参照すると競合する。公式は将来の破損を避けるため provider パッケージへの移行を案内している。

版を指定しないと `Microsoft.Data.Sqlite.Core` は 11.x になるため、両方の版を指定する。

Adapted (not in the official docs): Custom SQLite versions の bundle の導入コマンドのパッケージ名を `bundle_winsqlite3` へ置き換え、`--version` を付けた形。

```sh
dotnet add package Microsoft.Data.Sqlite.Core --version 10.0.16
dotnet add package SQLitePCLRaw.bundle_winsqlite3 --version 2.1.11
```

Custom SQLite versions のページは bundle を現在も掲載しているが、EF Core 11 の breaking changes の記述を優先している。

出典:

- Breaking changes in EF Core 11（https://learn.microsoft.com/en-us/ef/core/what-is-new/ef-core-11.0/breaking-changes 、2026-12-23 取得）
- Custom SQLite versions（https://learn.microsoft.com/en-us/dotnet/standard/data/sqlite/custom-versions 、2026-12-23 取得）
- NuGet: SQLitePCLRaw.bundle_winsqlite3（https://www.nuget.org/packages/SQLitePCLRaw.bundle_winsqlite3 、2026-12-23 取得。最終版 2.1.11 の出典）

## SQL Server クライアントの追加（Package Manager Console）

```powershell
Install-Package Microsoft.Data.SqlClient
```

Visual Studio の Package Manager Console で実行する。Windows 認証を使う場合は `Package.appxmanifest` の Capabilities タブで **Enterprise Authentication** を有効にする。

出典: https://learn.microsoft.com/en-us/windows/apps/develop/data-access/sql-server-database

## Azure Cosmos DB クライアントの追加（Package Manager Console）

```powershell
Install-Package Microsoft.Azure.Cosmos
```

Azure Cosmos DB for NoSQL client library for .NET。Package Manager Console は View -> Other Windows -> Package Manager Console から開く。

出典: https://learn.microsoft.com/en-us/windows/apps/develop/data-access/cosmos-db-data-access

## MySQL クライアントの追加（Package Manager Console）

```powershell
Install-Package MySql.Data
```

> **注意**: Windows 認証で `MySql.Data` を使うには MySQL Connector/NET 6.4.4 以降が必要（公式 Note）。

出典: https://learn.microsoft.com/en-us/windows/apps/develop/data-access/mysql-database

## MongoDB ドライバーの追加（Package Manager Console）

```powershell
Install-Package MongoDB.Driver
```

公式 MongoDB ドライバーの NuGet パッケージ。

出典: https://learn.microsoft.com/en-us/windows/apps/develop/data-access/mongodb-database
