#!/bin/bash
# 自动安装脚本

echo "🚀 开始安装合同分析工具（Gemini 版本）..."
echo ""

cd "$(dirname "$0")"

# 检查 Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误：未找到 python3"
    echo "请先安装 Python 3: brew install python3"
    exit 1
fi

echo "✅ 找到 Python: $(python3 --version)"
echo ""

# 创建虚拟环境
if [ -d "venv" ]; then
    echo "⚠️  虚拟环境已存在，跳过创建"
else
    echo "📦 创建虚拟环境..."
    python3 -m venv venv
    echo "✅ 虚拟环境创建完成"
fi
echo ""

# 激活虚拟环境
echo "🔧 激活虚拟环境..."
source venv/bin/activate

# 检查是否已安装
if pip show google-generativeai > /dev/null 2>&1; then
    echo "⚠️  google-generativeai 已安装，跳过"
else
    # 安装依赖
    echo "📥 安装依赖（google-generativeai）..."
    pip install -q google-generativeai
    echo "✅ 依赖安装完成"
fi
echo ""

echo "🎉 安装成功！"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "下一步："
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "1️⃣  获取免费 API Key（2分钟）"
echo "   访问：https://makersuite.google.com/app/apikey"
echo ""
echo "2️⃣  设置 API Key"
echo "   export GOOGLE_API_KEY='your-api-key-here'"
echo ""
echo "3️⃣  激活虚拟环境"
echo "   source venv/bin/activate"
echo ""
echo "4️⃣  运行工具"
echo "   python contract_analyzer_gemini.py sample_contracts/contract_low_risk.txt"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "💡 提示：也可以使用一键运行脚本"
echo "   ./run.sh sample_contracts/contract_low_risk.txt"
echo ""
