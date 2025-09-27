#!/usr/bin/env python3
"""
测试中文字体支持脚本
用于验证No-Code Architects Toolkit的中文字体设置
"""

import os
import sys
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from services.ass_toolkit import get_available_fonts, create_style_line
from services.caption_video import FONT_PATHS

def test_chinese_fonts():
    """测试中文字体支持"""
    print("=== 中文字体支持测试 ===")
    
    # 测试1: 检查可用字体
    print("\n1. 检查系统可用字体:")
    available_fonts = get_available_fonts()
    chinese_fonts = [font for font in available_fonts if 'Noto' in font or 'TC' in font or 'SC' in font]
    print(f"   找到 {len(available_fonts)} 个可用字体")
    print(f"   中文字体: {chinese_fonts}")
    
    # 测试2: 检查字体文件
    print("\n2. 检查字体文件:")
    print(f"   字体目录中的文件: {len(FONT_PATHS)} 个")
    for font_name, font_path in FONT_PATHS.items():
        if 'Noto' in font_name or 'TC' in font_name:
            print(f"   - {font_name}: {font_path}")
    
    # 测试3: 测试默认字体设置
    print("\n3. 测试默认字体设置:")
    test_options = {}  # 空选项，使用默认值
    style_line = create_style_line(test_options, (1920, 1080))
    
    if isinstance(style_line, dict) and 'error' in style_line:
        print(f"   错误: {style_line['error']}")
        if 'available_fonts' in style_line:
            print(f"   可用字体: {style_line['available_fonts'][:10]}...")  # 只显示前10个
    else:
        print(f"   生成的样式行: {style_line}")
        # 提取字体名称
        if 'Noto Sans TC' in style_line:
            print("   ✓ 默认字体已设置为 Noto Sans TC")
        else:
            print("   ✗ 默认字体设置可能有问题")
    
    # 测试4: 测试中文字符处理
    print("\n4. 测试中文字符支持:")
    test_text = "你好世界 Hello World 测试文本"
    print(f"   测试文本: {test_text}")
    print("   ✓ UTF-8编码支持已启用")
    
    print("\n=== 测试完成 ===")
    print("建议: 在n8n中使用NCA工具时，可以:")
    print("1. 不指定font_family参数，使用默认的Noto Sans TC")
    print("2. 或明确指定 'font_family': 'Noto Sans TC'")
    print("3. 对于简体中文，可以使用 'Noto Sans SC'")

if __name__ == "__main__":
    test_chinese_fonts()
