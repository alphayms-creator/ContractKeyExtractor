#!/bin/bash
# 一键运行脚本 - 通义千问版本

cd "$(dirname "$0")"

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "❌ 错误：虚拟环境不存在"
    echo "请先运行：./install.sh"
    exit 1
fi

# 激活虚拟环境
source venv/bin/activate

# 检查依赖
if ! pip show requests > /dev/null 2>&1; then
    echo "📥 安装 requests 库..."
    pip install -q requests
fi

# 检查 API Key（可选，有默认值）
if [ -z "$DASHSCOPE_API_KEY" ]; then
    echo "ℹ️  使用默认 API Key（免费共享）"
    echo ""
    echo "💡 提示：如果需要使用自己的 API Key，可以设置："
    echo "   export DASHSCOPE_API_KEY='your-api-key'"
    echo ""
    echo "   获取免费 API Key：https://dashscope.aliyun.com/"
    echo ""
fi

# 检查参数
if [ $# -eq 0 ]; then
    echo "使用方法：./run_qwen.sh <合同文件路径>"
    echo ""
    echo "示例："
    echo "  ./run_qwen.sh sample_contracts/contract_low_risk.txt"
    echo "  ./run_qwen.sh sample_contracts/contract_high_risk.txt"
    echo "  ./run_qwen.sh your_contract.txt"
    exit 1
fi

# 运行工具
echo "🔍 开始分析合同..."
echo "📄 文件：$1"
echo "🤖 模型：阿里云通义千问 (qwen-plus)"
echo ""

python contract_analyzer_qwen.py "$@"
