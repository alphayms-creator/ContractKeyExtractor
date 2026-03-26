#!/usr/bin/env python3
"""
合同关键条款提取器 - 通义千问版本
使用阿里云通义千问 API（国内免费，每天100万tokens）
"""

import json
import os
import sys
from typing import Dict, Optional
import requests


class ContractAnalyzerQwen:
    """合同分析器 - 通义千问版本"""

    def __init__(self, api_key: Optional[str] = None):
        """
        初始化分析器

        Args:
            api_key: 阿里云 API key，如果不提供则使用默认 Key
        """
        # 默认 API Key（免费提供使用）
        default_api_key = "sk-0e484809b5ef4f9aa7610a7c017c2c6a"

        # 优先级：传入参数 > 环境变量 > 默认 Key
        self.api_key = api_key or os.environ.get("DASHSCOPE_API_KEY") or default_api_key

        if not self.api_key:
            raise ValueError(
                "未找到通义千问 API Key。\n"
                "获取方式：https://dashscope.aliyun.com/"
            )

        self.api_url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"

    def analyze_contract(self, contract_text: str) -> Dict:
        """
        分析合同文本

        Args:
            contract_text: 合同原文

        Returns:
            包含分析结果的字典
        """
        prompt = self._build_analysis_prompt(contract_text)

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "qwen-plus",  # 使用 qwen-plus，质量更好
            "input": {
                "messages": [
                    {
                        "role": "system",
                        "content": "你是一位专业的合同分析专家，擅长识别合同中的关键条款和风险点。"
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            },
            "parameters": {
                "result_format": "message",
                "temperature": 0.1,
                "max_tokens": 8000
            }
        }

        try:
            response = requests.post(self.api_url, headers=headers, json=data, timeout=60)

            if response.status_code != 200:
                raise Exception(f"API 请求失败: {response.status_code} - {response.text}")

            result_data = response.json()

            # 提取响应内容
            if "output" in result_data and "choices" in result_data["output"]:
                result_text = result_data["output"]["choices"][0]["message"]["content"]
            else:
                raise Exception(f"响应格式错误: {result_data}")

            # 提取 JSON 部分
            if "```json" in result_text:
                json_start = result_text.find("```json") + 7
                json_end = result_text.find("```", json_start)
                result_text = result_text[json_start:json_end].strip()
            elif "```" in result_text:
                json_start = result_text.find("```") + 3
                json_end = result_text.find("```", json_start)
                result_text = result_text[json_start:json_end].strip()

            # 解析 JSON
            result = json.loads(result_text)
            return result

        except json.JSONDecodeError as e:
            print(f"JSON 解析错误：{e}")
            print(f"原始响应：{result_text[:500]}...")
            raise
        except Exception as e:
            print(f"分析过程出错：{e}")
            raise

    def _build_analysis_prompt(self, contract_text: str) -> str:
        """构建分析提示词"""
        return f"""请仔细分析以下合同文本，并按照指定格式输出分析结果。

合同文本：
{contract_text}

请按照以下要求进行分析，并以 JSON 格式输出：

1. **关键条款提取**：提取以下关键条款（如果存在）
   - 付款条件（payment_terms）
   - 违约责任（breach_liability）
   - 保密条款（confidentiality）
   - 终止条件（termination_conditions）
   - 其他重要条款（other_important_clauses）

2. **风险条款标注**：识别对用户（签约方）不利的条款
   - 标注风险等级：高风险、中风险、低风险
   - 说明具体风险点

3. **白话文翻译**：将法律语言转化为普通人能理解的表达

4. **缺失条款提示**：检查是否缺少重要条款，如果缺失则提醒

输出格式（必须是有效的 JSON，不要包含任何其他文字）：
```json
{{
  "key_clauses": {{
    "payment_terms": {{
      "original": "原文摘录",
      "plain_language": "白话翻译",
      "exists": true
    }},
    "breach_liability": {{
      "original": "原文摘录",
      "plain_language": "白话翻译",
      "exists": true
    }},
    "confidentiality": {{
      "original": "原文摘录",
      "plain_language": "白话翻译",
      "exists": true
    }},
    "termination_conditions": {{
      "original": "原文摘录",
      "plain_language": "白话翻译",
      "exists": true
    }},
    "other_important_clauses": [
      {{
        "title": "条款名称",
        "original": "原文摘录",
        "plain_language": "白话翻译"
      }}
    ]
  }},
  "risk_clauses": [
    {{
      "clause": "风险条款原文",
      "risk_level": "高风险",
      "risk_description": "风险说明",
      "plain_language": "白话解释为什么这个条款对你不利"
    }}
  ],
  "missing_clauses": [
    {{
      "clause_name": "缺失条款名称",
      "importance": "重要性说明",
      "suggestion": "建议补充的内容"
    }}
  ],
  "overall_risk_assessment": {{
    "level": "低风险",
    "summary": "整体风险评估摘要"
  }}
}}
```

重要提示：
- 只输出 JSON 格式的内容，不要添加任何解释性文字
- 确保 JSON 格式正确，所有字符串都用双引号
- 风险等级只能是：高风险、中风险、低风险
- 整体风险评估的 level 只能是：低风险、中风险、高风险"""

    def format_report(self, analysis_result: Dict) -> str:
        """
        格式化分析报告为易读的文本

        Args:
            analysis_result: 分析结果字典

        Returns:
            格式化的报告文本
        """
        report = []
        report.append("=" * 80)
        report.append("合同分析报告".center(76))
        report.append("=" * 80)
        report.append("")

        # 整体风险评估
        overall = analysis_result.get("overall_risk_assessment", {})
        report.append("【整体风险评估】")
        report.append(f"风险等级：{overall.get('level', '未知')}")
        report.append(f"评估摘要：{overall.get('summary', '无')}")
        report.append("")
        report.append("-" * 80)
        report.append("")

        # 关键条款
        report.append("【关键条款提取】")
        report.append("")
        key_clauses = analysis_result.get("key_clauses", {})

        clause_titles = {
            "payment_terms": "1. 付款条件",
            "breach_liability": "2. 违约责任",
            "confidentiality": "3. 保密条款",
            "termination_conditions": "4. 终止条件"
        }

        for key, title in clause_titles.items():
            clause = key_clauses.get(key, {})
            report.append(title)
            if clause.get("exists"):
                report.append(f"   原文：{clause.get('original', '无')}")
                report.append(f"   白话：{clause.get('plain_language', '无')}")
            else:
                report.append("   ⚠️  该条款未在合同中找到")
            report.append("")

        # 其他重要条款
        other_clauses = key_clauses.get("other_important_clauses", [])
        if other_clauses:
            report.append("5. 其他重要条款")
            for i, clause in enumerate(other_clauses, 1):
                report.append(f"   {i}) {clause.get('title', '未命名')}")
                report.append(f"      原文：{clause.get('original', '无')}")
                report.append(f"      白话：{clause.get('plain_language', '无')}")
                report.append("")

        report.append("-" * 80)
        report.append("")

        # 风险条款
        risk_clauses = analysis_result.get("risk_clauses", [])
        if risk_clauses:
            report.append("【⚠️  风险条款警示】")
            report.append("")
            for i, risk in enumerate(risk_clauses, 1):
                risk_level = risk.get("risk_level", "未知")
                risk_icon = "🔴" if "高" in risk_level else "🟡" if "中" in risk_level else "🟢"
                report.append(f"{risk_icon} 风险 #{i} - {risk_level}")
                report.append(f"   条款原文：{risk.get('clause', '无')}")
                report.append(f"   风险说明：{risk.get('risk_description', '无')}")
                report.append(f"   白话解释：{risk.get('plain_language', '无')}")
                report.append("")
        else:
            report.append("【风险条款警示】")
            report.append("✅ 未发现明显不利条款")
            report.append("")

        report.append("-" * 80)
        report.append("")

        # 缺失条款
        missing_clauses = analysis_result.get("missing_clauses", [])
        if missing_clauses:
            report.append("【⚠️  缺失条款提示】")
            report.append("")
            for i, missing in enumerate(missing_clauses, 1):
                report.append(f"{i}. {missing.get('clause_name', '未命名')}")
                report.append(f"   重要性：{missing.get('importance', '无')}")
                report.append(f"   建议：{missing.get('suggestion', '无')}")
                report.append("")
        else:
            report.append("【缺失条款提示】")
            report.append("✅ 重要条款齐全")
            report.append("")

        report.append("=" * 80)
        report.append("")
        report.append("免责声明：")
        report.append("本分析报告仅供参考，不构成法律意见。合同签署前请咨询专业律师。")
        report.append("本工具使用 AI 技术进行分析，可能存在理解偏差，请以实际法律条文为准。")
        report.append("")
        report.append("本工具使用阿里云通义千问模型")
        report.append("=" * 80)

        return "\n".join(report)


def main():
    """主函数"""
    if len(sys.argv) < 2:
        print("合同关键条款提取器 - 通义千问版本")
        print()
        print("使用方法：python contract_analyzer_qwen.py <合同文件路径>")
        print("示例：python contract_analyzer_qwen.py sample_contracts/contract_low_risk.txt")
        print()
        print("配置 API Key：")
        print("  export DASHSCOPE_API_KEY='sk-xxx'")
        print("  获取方式：https://dashscope.aliyun.com/")
        print()
        print("通义千问 API 免费额度：")
        print("  - 每天 100 万 tokens（免费）")
        print("  - 国内访问速度快")
        print("  - 无需科学上网")
        sys.exit(1)

    contract_file = sys.argv[1]

    if not os.path.exists(contract_file):
        print(f"错误：文件不存在 - {contract_file}")
        sys.exit(1)

    # 读取合同文本
    with open(contract_file, 'r', encoding='utf-8') as f:
        contract_text = f.read()

    print("正在分析合同，请稍候...")
    print(f"使用模型：阿里云通义千问 (qwen-plus)")
    print()

    try:
        # 创建分析器并分析
        analyzer = ContractAnalyzerQwen()
        result = analyzer.analyze_contract(contract_text)

        # 输出报告
        report = analyzer.format_report(result)
        print(report)

        # 保存结果
        output_file = contract_file.replace('.txt', '_analysis_qwen.json')
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)

        report_file = contract_file.replace('.txt', '_report_qwen.txt')
        with open(report_file, 'w', encoding='utf-8') as f:
            f.write(report)

        print(f"\n分析结果已保存：")
        print(f"  - JSON 格式：{output_file}")
        print(f"  - 报告格式：{report_file}")

    except Exception as e:
        print(f"\n分析失败：{e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
