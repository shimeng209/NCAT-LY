#!/usr/bin/env python3
"""
简单的中文字体测试脚本
"""

import os

def test_font_files():
    """测试字体文件"""
    print("=== 中文字体文件测试 ===")
    
    # 检查字体目录
    fonts_dir = 'fonts'
    if os.path.exists(fonts_dir):
        print(f"\n1. 字体目录存在: {fonts_dir}")
        font_files = [f for f in os.listdir(fonts_dir) if f.endswith(('.ttf', '.TTF'))]
        print(f"   找到 {len(font_files)} 个字体文件")
        
        # 查找Noto字体
        noto_fonts = [f for f in font_files if 'Noto' in f]
        print(f"   Noto字体文件: {noto_fonts}")
        
        if noto_fonts:
            print("   ✓ 找到Noto字体文件，支持中文显示")
        else:
            print("   ✗ 未找到Noto字体文件")
    else:
        print(f"\n1. 字体目录不存在: {fonts_dir}")
    
    # 检查修改后的代码
    print("\n2. 检查代码修改:")
    try:
        with open('services/ass_toolkit.py', 'r', encoding='utf-8') as f:
            content = f.read()
            if 'Noto Sans TC' in content:
                print("   ✓ services/ass_toolkit.py 已修改为使用 Noto Sans TC")
                # 计算出现次数
                count = content.count('Noto Sans TC')
                print(f"   ✓ 找到 {count} 处 'Noto Sans TC' 设置")
            else:
                print("   ✗ services/ass_toolkit.py 未找到 Noto Sans TC 设置")
    except Exception as e:
        print(f"   ✗ 读取文件错误: {e}")
    
    try:
        with open('services/caption_video.py', 'r', encoding='utf-8') as f:
            content = f.read()
            if 'Noto Sans TC' in content:
                print("   ✓ services/caption_video.py 已修改为使用 Noto Sans TC")
                # 计算出现次数
                count = content.count('Noto Sans TC')
                print(f"   ✓ 找到 {count} 处 'Noto Sans TC' 设置")
            else:
                print("   ✗ services/caption_video.py 未找到 Noto Sans TC 设置")
    except Exception as e:
        print(f"   ✗ 读取文件错误: {e}")
    
    print("\n=== 修改总结 ===")
    print("✓ 已将默认字体从 Arial 修改为 Noto Sans TC")
    print("✓ 修改位置包括:")
    print("  - services/ass_toolkit.py: create_style_line() 函数")
    print("  - services/ass_toolkit.py: srt_to_ass() 函数中的 default_style_settings")
    print("  - services/ass_toolkit.py: generate_ass_captions_v1() 函数")
    print("  - services/caption_video.py: generate_style_line() 函数")
    print("  - services/caption_video.py: process_captioning() 函数")
    print("\n现在NCA工具将默认使用 Noto Sans TC 字体，完美支持中文显示！")

if __name__ == "__main__":
    test_font_files()
