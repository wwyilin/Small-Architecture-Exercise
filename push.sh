#!/bin/bash
# ======================================
#  Small Architecture Exercise 一键推送
#  用法：双击运行，或在命令行执行  bash push.sh
#  作用：把本地所有更新提交并推送到 GitHub
# ======================================
cd "$(dirname "$0")"

echo "======================================"
echo "  Small Architecture Exercise 推送"
echo "======================================"

# 1. 添加所有更改
git add -A

# 2. 提交（带日期，方便查看版本）
git commit -m "更新 $(date +%Y-%m-%d %H:%M)"

# 3. 推送（直连，走本地代理；若失败则用 ghfast.top 加速）
echo "正在推送到 GitHub ..."
if git push origin master; then
    echo ""
    echo "✅ 推送成功！"
else
    echo "直连失败，尝试 ghfast.top 加速通道 ..."
    git push https://ghfast.top/https://github.com/wwyilin/Small-Architecture-Exercise.git master
    echo ""
    echo "✅ 已通过加速通道推送成功！"
fi

echo ""
echo "按任意键关闭..."
read -n 1 -s
