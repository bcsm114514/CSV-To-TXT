import os
import glob
import csv

def merge_csv_first_columns_to_txt(directory_path, output_txt_path):
    """
    合并目录下所有CSV文件的第一列，并保存到TXT文件中
    
    参数:
    directory_path (str): 要搜索CSV文件的目录路径
    output_txt_path (str): 输出的TXT文件路径
    """
    # 获取目录下所有CSV文件的路径
    csv_files = glob.glob(os.path.join(directory_path, "*.csv"))
    
    if not csv_files:
        print(f"在目录 {directory_path} 中未找到CSV文件")
        return
    
    print(f"找到 {len(csv_files)} 个CSV文件")
    
    # 打开输出文件
    with open(output_txt_path, 'w', encoding='utf-8') as txt_file:
        for csv_file in csv_files:
            try:
                # 读取CSV文件的第一列
                with open(csv_file, 'r', encoding='utf-8') as f:
                    reader = csv.reader(f)
                    
                    # 提取每一行的第一列数据并写入TXT文件
                    for row in reader:
                        if row:  # 确保行不为空
                            txt_file.write(f"{row[0]}\n")
                    
                print(f"已处理: {csv_file}")
                
            except Exception as e:
                print(f"处理文件 {csv_file} 时出错: {str(e)}")
    
    print(f"所有CSV文件的第一列数据已合并保存到: {output_txt_path}")

if __name__ == "__main__":
    # 设置目录路径和输出文件路径
    directory = input("请输入要处理的目录路径: ").strip()
    output_file = input("请输入输出TXT文件路径: ").strip()
    
    # 如果用户没有输入输出文件路径，使用默认值
    if not output_file:
        output_file = "merged_first_columns.txt"
    
    # 调用函数
    merge_csv_first_columns_to_txt(directory, output_file)
