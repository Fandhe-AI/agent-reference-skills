#!/bin/bash
# ai-apis では使わない（前例の regen.sh は rm -rf を含むため中身を差し替えた）。emit は試行用の親ディレクトリに出す。
echo "regen.sh is disabled for ai-apis (no deletion). Use emit.py into a fresh parent dir." >&2; exit 1
