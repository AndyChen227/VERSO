#!/bin/sh
# 生成 REVIEW-BUNDLE.md：把当前规格书、决策日志、最新评审记录、内容样本合成一个文件，供 NotebookLM 用一个固定链接读取。
set -e
cd "$(dirname "$0")/.."
SPEC=$(ls docs/specs/interaction-visual-spec-v*.md | sort -V | tail -1)
REVIEW=$(ls docs/reviews/2*.md 2>/dev/null | sort | tail -1)
{
  echo "# VERSO 评审合集（自动生成，勿直接编辑）"
  echo
  echo "包含：当前规格书 \`$SPEC\`、决策日志、最新评审记录 \`$REVIEW\`、内容样本 \`docs/samples/SAMPLES.md\`。源文件见仓库 docs/ 目录。"
  echo
  echo "---"; echo
  cat "$SPEC"; echo; echo "---"; echo
  cat docs/decisions/decision-log.md; echo
  if [ -n "$REVIEW" ]; then echo "---"; echo; cat "$REVIEW"; echo; fi
  if [ -f docs/samples/SAMPLES.md ]; then echo "---"; echo; cat docs/samples/SAMPLES.md; fi
} > REVIEW-BUNDLE.md
