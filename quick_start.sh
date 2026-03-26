#!/bin/bash
# 快速开始脚本 - 无需配置，直接运行

echo "🚀 合同分析工具 - 快速开始"
echo ""

cd "$(dirname "$0")"

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "📦 首次使用，正在自动安装..."
    ./install.sh
    echo ""
fi

# 激活虚拟环境
source venv/bin/activate

# 检查依赖
if ! pip show requests > /dev/null 2>&1; then
    echo "📥 安装依赖..."
    pip install -q requests
fi

# 检查参数
if [ $# -eq 0 ]; then
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "使用方法："
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "  ./quick_start.sh <合同文件路径>"
    echo ""
    echo "示例："
    echo "  ./quick_start.sh sample_contracts/contract_low_risk.txt"
    echo "  ./quick_start.sh sample_contracts/contract_high_risk.txt"
    echo "  ./quick_start.sh your_contract.txt"
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "💡 提示："
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo ""
    echo "  ✅ 无需配置 API Key，开箱即用"
    echo "  ✅ 完全免费，国内可用"
    echo "  ✅ 自动安装依赖"
    echo ""
    exit 1
fi

# 运行工具
echo "🔍 开始分析合同..."
echo "📄 文件：$1"
echo "🤖 模型：阿里云通义千问 (qwen-plus)"
echo "🔑 使用：默认 API Key（免费共享）"
echo ""

python contract_analyzer_qwen.py "$@"

exit_code=$?

if [ $exit_code -eq 0 ]; then
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "✅ 分析完成！"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
fi

exit $exit_code
