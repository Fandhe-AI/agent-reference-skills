# hipify

hipify-perl one-shot CUDA-to-HIP conversion, in-place migration, and translation statistics. Source: HIPIFY/how-to/hipify-perl, reference/hipify-perl-cmd, how-to/hipify-clang (therock-10.2)

## ワンショット変換

```sh
hipify-perl square.cu -o square.cu.hip
```

CUDA ソース `square.cu` を HIP ソースへ変換し、`-o` で出力先ファイル名を指定する。

## インプレース変換

Adapted (not in the official docs): 公式のオプション表にある `-inplace` を上の例に付けたもの。

```sh
hipify-perl -inplace square.cu
```

`-inplace` は変換前のファイルを `.prehip` としてバックアップし、入力ファイル自体を HIP コードへ書き換える。

## 変換統計の表示

Adapted (not in the official docs): 公式のオプション表にある `-print-stats` を上の例に付けたもの。

```sh
hipify-perl -print-stats square.cu -o square.cu.hip
```

`-print-stats` は変換統計（変換されたもの・されなかったものの概要）を表示する。

## hipify-clang による変換

```sh
./hipify-clang cpp17.cu --cuda-path=/usr/local/cuda-12.9 -- -std=c++17
```

`hipify-clang` は CUDA ソースを AST に変換して処理する。CUDA のインストールが必須で、複数ある場合は `--cuda-path` で指定する。`--` 以降には Clang のオプション（C++ 標準など）を渡す。公式は、高度な変換には `hipify-perl` より包括的で正確な `hipify-clang` を使うよう案内している。
