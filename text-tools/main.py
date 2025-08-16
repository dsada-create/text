#!/usr/bin/env python3
"""
TextToolkit v1.0
==================
Developer: Sarah_codes (开源爱好者)
用途: 文本分析与处理工具集

这个项目遵循PEP8规范，代码风格比较工整
"""

import re
import sys
from typing import Dict, Any
from mcp.server.fastmcp import FastMCP


class TextProcessor:
    """文本处理器类 - 我喜欢用面向对象的方式"""
    
    def __init__(self):
        self.name = "TextProcessor"
    
    def analyze_text(self, text: str) -> Dict[str, Any]:
        """文本分析核心方法"""
        if not text:
            return {"error": "输入文本为空"}
        
        # 统计各种信息
        stats = {
            "total_chars": len(text),
            "chars_no_space": len(text.replace(" ", "")),
            "lines": len(text.split("\n")),
            "words": len(re.findall(r'\b\w+\b|[\u4e00-\u9fff]', text)),
            "sentences": len(re.split(r'[.!?。！？]', text)) - 1,
            "paragraphs": len([p for p in text.split("\n\n") if p.strip()])
        }
        
        return stats
    
    def reverse_text(self, text: str) -> str:
        """反转文本"""
        return text[::-1] if text else ""
    
    def transform_case(self, text: str, mode: str) -> str:
        """大小写转换"""
        transformers = {
            "upper": str.upper,
            "lower": str.lower,
            "title": str.title,
            "capitalize": str.capitalize,
            "swapcase": str.swapcase
        }
        
        transformer = transformers.get(mode, str.upper)
        return transformer(text)


# 实例化处理器
processor = TextProcessor()

# MCP服务器实例
mcp = FastMCP("TextToolkit")


@mcp.tool()
def analyze(text: str) -> str:
    """分析文本统计信息"""
    stats = processor.analyze_text(text)
    
    if "error" in stats:
        return f"❌ {stats['error']}"
    
    # 格式化输出
    report = "📊 文本分析报告\n"
    report += "=" * 20 + "\n"
    report += f"字符总数: {stats['total_chars']:,}\n"
    report += f"非空字符: {stats['chars_no_space']:,}\n"
    report += f"单词数量: {stats['words']:,}\n"
    report += f"句子数量: {stats['sentences']:,}\n"
    report += f"段落数量: {stats['paragraphs']:,}\n"
    report += f"行数: {stats['lines']:,}\n"
    
    return report


@mcp.tool()
def reverse(text: str) -> str:
    """反转文本内容"""
    if not text:
        return "⚠️ 请提供要反转的文本"
    
    reversed_text = processor.reverse_text(text)
    return f"🔄 反转结果:\n{reversed_text}"


@mcp.tool()
def change_case(text: str, case_type: str = "upper") -> str:
    """
    文本大小写转换
    支持的类型: upper, lower, title, capitalize, swapcase
    """
    if not text:
        return "⚠️ 文本内容不能为空"
    
    # 验证转换类型
    valid_types = ["upper", "lower", "title", "capitalize", "swapcase"]
    if case_type not in valid_types:
        return f"❌ 不支持的转换类型: {case_type}\n支持类型: {', '.join(valid_types)}"
    
    result = processor.transform_case(text, case_type)
    return f"🔤 {case_type}转换结果:\n{result}"


# 程序主入口
def main():
    """主函数"""
    print(f"[INFO] {processor.name} 启动中...")
    text_toolkit.run()


if __name__ == "__main__":
   mcp.run(transport="sse")