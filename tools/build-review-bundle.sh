#!/bin/sh
# 生成 REVIEW-BUNDLE.md：把当前规格书、决策日志、最新评审记录、内容样本合成一个文件，供 NotebookLM 用一个固定链接读取。
set -e
cd "$(dirname "$0")/.."
SPEC=$(ls docs/specs/interaction-visual-spec-v*.md | sort -V | tail -1)
# 最新评审 = 最近一次提交的评审文件（同一天多份时按文件名排序不可靠）；未提交的新文件优先
REVIEW=$(for f in docs/reviews/2*.md; do t=$(git log -1 --format=%ct -- "$f" 2>/dev/null); echo "${t:-9999999999} $f"; done | sort -n | tail -1 | cut -d' ' -f2)
{
  echo "# VERSO 评审合集（自动生成，勿直接编辑）"
  echo
  echo "包含：当前规格书 \`$SPEC\`、决策日志、最新评审记录 \`$REVIEW\`、进行中的研究（docs/research/）、设计与原型说明 \`design/README.md\`、内容样本 \`docs/samples/SAMPLES.md\`。源文件见仓库 docs/ 目录。"
  echo
  echo "---"; echo
  cat "$SPEC"; echo; echo "---"; echo
  cat docs/decisions/decision-log.md; echo
  if [ -n "$REVIEW" ]; then echo "---"; echo; cat "$REVIEW"; echo; fi
  for f in docs/research/*/README.md docs/research/*/*-r*.md; do [ -f "$f" ] && { echo "---"; echo; cat "$f"; echo; }; done
  if [ -f design/README.md ]; then echo "---"; echo; cat design/README.md; echo; fi
  if [ -f docs/samples/SAMPLES.md ]; then echo "---"; echo; cat docs/samples/SAMPLES.md; fi
} > REVIEW-BUNDLE.md
