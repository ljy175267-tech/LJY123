import ezdxf
import os

# ========== 配置参数 ==========
input_dir = r"D:\CAD_Data\DXF_Source"    # 存放原始 DXF 的文件夹
output_dir = r"D:\CAD_Data\DXF_Output"  # 处理后的输出文件夹
find_text = "JZ-01"                     # 要查找的文字
replace_text = "WATER_SUPPLY"           # 替换后的新文字
# ==============================

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# 遍历文件夹中所有 DXF 文件
for filename in os.listdir(input_dir):
    if filename.lower().endswith(".dxf"):
        file_path = os.path.join(input_dir, filename)
        print(f"正在处理: {filename}...")
        
        try:
            # 读取 DXF 文件
            doc = ezdxf.readfile(file_path)
            
            # 获取模型空间（Model Space）
            msp = doc.modelspace()
            
            # 遍历所有文字实体 (TEXT 和 MTEXT)
            for entity in msp.query('TEXT MTEXT'):
                if entity.dxf.text == find_text:  # 精确匹配
                    entity.dxf.text = replace_text
                    print(f"   -> 替换了文字实体: {find_text} -> {replace_text}")
            
            # 保存为新文件（或覆盖原文件）
            output_path = os.path.join(output_dir, filename)
            doc.saveas(output_path)
            print(f"✅ 保存完成: {output_path}")
            
        except Exception as e:
            print(f"❌ 处理 {filename} 出错: {e}")

print("CAD 批量文字替换结束！")