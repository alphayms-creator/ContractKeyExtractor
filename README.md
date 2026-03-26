# 合同关键条款提取器

基于阿里云通义千问 API 的智能合同分析工具

## ✨ 核心特点

- ✅ **开箱即用** - 无需配置，直接运行
- ✅ **完全免费** - 内置 API Key，免费共享使用
- ✅ **国内可用** - 无需科学上网
- ✅ **速度快** - 约 30 秒分析一份合同
- ✅ **质量优秀** - 使用通义千问 qwen-plus 模型

## 🚀 快速开始

### 一键运行（推荐）

```bash
./quick_start.sh sample_contracts/contract_low_risk.txt
```

就这么简单！首次运行会自动安装依赖。

### 标准运行

```bash
# 1. 安装（仅首次）
./install.sh

# 2. 运行
./run_qwen.sh sample_contracts/contract_low_risk.txt
```

## 📊 功能特性

### 核心功能

- **关键条款提取** - 自动识别付款条件、违约责任、保密条款、终止条件
- **风险条款标注** - 按高/中/低风险分级标注不利条款
- **白话文翻译** - 将法律语言转化为通俗易懂的表达
- **缺失条款提示** - 检查重要条款是否缺失
- **整体风险评估** - 给出综合风险评级和建议

### 输出示例

```
【整体风险评估】
风险等级：高风险
评估摘要：这是一份极度不公平的霸王合同...

【关键条款提取】
1. 付款条件
   原文：合同总金额为人民币10万元整...
   白话：总共10万元，签合同当天就要一次性付清全款...

【⚠️  风险条款警示】
🔴 风险 #1 - 高风险
   条款原文：费用一经支付，任何情况下均不予退还
   白话解释：你付了10万后，无论对方服务好坏，钱都拿不回来...
```

## 💡 使用示例

### 分析示例合同

```bash
# 低风险合同
./quick_start.sh sample_contracts/contract_low_risk.txt

# 高风险合同
./quick_start.sh sample_contracts/contract_high_risk.txt
```

### 分析你自己的合同

```bash
./quick_start.sh your_contract.txt
```

### 查看结果

工具会生成两个文件：

```bash
# 查看文本报告
cat your_contract_report_qwen.txt

# 查看 JSON 数据
cat your_contract_analysis_qwen.json
```

## 📁 项目结构

```
contract_analyzer/
├── quick_start.sh                     # 一键运行脚本 ⭐
├── contract_analyzer_qwen.py          # 核心分析工具
├── install.sh                         # 自动安装脚本
├── run_qwen.sh                        # 标准运行脚本
├── requirements.txt                   # 依赖列表
├── sample_contracts/                  # 示例合同
│   ├── contract_low_risk.txt         # 低风险合同
│   └── contract_high_risk.txt        # 高风险合同
├── README.md                          # 本文件
├── DISCLAIMER.md                      # 免责声明（必读）
├── 快速开始.txt                       # 快速参考
└── 项目说明.txt                       # 项目总结
```

## 🎯 使用场景

### ✅ 适用场景

- **个人用户** - 签署服务合同前的风险评估
- **小企业** - 供应商合同初步审查
- **学习教育** - 法律知识教学和案例分析
- **快速筛选** - 批量合同的初步风险评估

### ⚠️ 使用限制

- **不能替代律师** - 重要合同请务必咨询专业律师
- **可能有偏差** - AI 分析可能存在理解偏差
- **仅供参考** - 不构成法律意见

详见 [DISCLAIMER.md](DISCLAIMER.md)

## ❓ 常见问题

### Q: 真的不需要配置吗？

**A:** 是的！工具内置了免费的 API Key，直接运行即可。

### Q: 完全免费吗？

**A:** 是的！使用共享的 API Key，完全免费。如果需要更高的配额，可以申请自己的 API Key。

### Q: 如何使用自己的 API Key？

**A:** 如果你有自己的 API Key，可以这样设置：

```bash
export DASHSCOPE_API_KEY='your-api-key'
./run_qwen.sh your_contract.txt
```

获取方式：https://dashscope.aliyun.com/

### Q: 需要科学上网吗？

**A:** 不需要！通义千问是阿里云的国内服务。

### Q: 分析质量如何？

**A:** 使用通义千问 qwen-plus 模型，分析质量优秀，已经过大量测试验证。

### Q: 可以分享给其他人吗？

**A:** 可以！项目已配置为开箱即用，直接分享整个目录即可。

### Q: macOS 提示找不到 pip？

**A:** 使用 `./quick_start.sh`，会自动处理所有依赖安装。

## 🔧 高级用法

### 批量分析

```bash
# 分析多个合同
for file in contracts/*.txt; do
    ./quick_start.sh "$file"
done
```

### Python 集成

```python
from contract_analyzer_qwen import ContractAnalyzerQwen

# 创建分析器（自动使用默认 API Key）
analyzer = ContractAnalyzerQwen()

# 分析合同
with open('contract.txt', 'r') as f:
    text = f.read()

result = analyzer.analyze_contract(text)
print(result['overall_risk_assessment']['level'])
```

### 使用自定义 API Key

```python
# 使用自己的 API Key
analyzer = ContractAnalyzerQwen(api_key='your-api-key')
```

## 📖 安装说明

### 自动安装（推荐）

```bash
./install.sh
```

### 手动安装

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install requests
```

## ⚠️ 重要提示

**本工具仅供参考，不构成法律意见。**

- 重要合同签署前请务必咨询专业律师
- AI 分析可能存在理解偏差
- 以实际法律条文和司法解释为准

**何时必须咨询律师：**
- ✓ 涉及金额较大（如超过10万元）
- ✓ 长期合同（如服务期限超过1年）
- ✓ 涉及知识产权转让或许可
- ✓ 涉及不动产交易
- ✓ 劳动合同、股权转让、投资协议
- ✓ 对方提供的格式合同且拒绝修改
- ✓ 包含仲裁条款、管辖约定
- ✓ 涉及跨境交易
- ✓ 对合同条款存在疑问或不理解时

详见 [DISCLAIMER.md](DISCLAIMER.md)

## 🔐 关于 API Key

本工具内置了作者提供的免费 API Key，供大家共享使用。

**使用说明：**
- ✅ 完全免费，无需注册
- ✅ 每天 100 万 tokens 配额（共享）
- ✅ 适合个人和小团队使用
- ⚠️ 如需更高配额，建议申请自己的 Key

**申请自己的 API Key：**
1. 访问：https://dashscope.aliyun.com/
2. 用阿里云账号登录
3. 创建 API Key（每天 100 万 tokens 免费）

## 🔧 技术细节

- **Python 版本**: 3.7+
- **依赖库**: requests
- **API**: 阿里云通义千问 API
- **模型**: qwen-plus

## 📞 技术支持

- 阿里云通义千问：https://dashscope.aliyun.com/

## 📄 许可证

MIT License

---

**版本**: v1.0.0
**更新**: 2026年3月26日
**状态**: ✅ 开箱即用
