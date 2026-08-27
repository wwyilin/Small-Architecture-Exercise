#!/bin/bash
# 一键推送脚本（解决 GitHub 直连不稳定问题）
# 用法：双击运行，或在命令行执行  bash push.sh
cd "$(dirname "$0")"
echo "======================================"
echo "  Small Architecture Exercise 推送"
echo "======================================"
git push https://ghfast.top/https://github.com/wwyilin/Small-Architecture-Exercise.git master
echo ""
echo "推送完成！按任意键关闭..."
read -n 1 -s
