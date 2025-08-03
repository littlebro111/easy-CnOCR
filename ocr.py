import os
from cnocr import CnOcr

# 可用模型列表：https://cnocr.readthedocs.io/zh-cn/latest/models/
# 注意：如果换模型后在PyCharm中右键直接运行报错，显示找不到模型文件，
# 可以改用终端命令行运行文件，就可以下载模型文件并正常运行了。
# 检测模型：
DETECTION_MODELS = [
    'ch_PP-OCRv5_det',
    'ch_PP-OCRv5_det_server',  # 模型更大，所需时间更长
    'en_PP-OCRv3_det',  # 更适用于英文
    'db_resnet34',
    'db_mobilenet_v3',
    'db_shufflenet_v2'
]

# 识别模型：
RECOGNITION_MODELS = [
    'densenet_lite_136-gru',
    'scene-densenet_lite_136-gru',
    'doc-densenet_lite_136-gru',
    'ch_PP-OCRv5',
    'ch_PP-OCRv5_server',  # 模型更大，所需时间更长
    'en_PP-OCRv4',  # 更适用于英文
    'chinese_cht_PP-OCRv3',  # 更适用于繁体中文
    'japan_PP-OCRv3',  # 更适用于日文
    'korean_PP-OCRv3',  # 更适用于韩文
    'latin_PP-OCRv3',  # 更适用于拉丁文
    'arabic_PP-OCRv3'  # 更适用于阿拉伯文
]

# 支持的图像格式
SUPPORTED_IMAGE_FORMATS = ('.png', '.jpg', '.jpeg', '.bmp', '.gif')


def process_single_image(ocr: CnOcr, img_path: str, output_file, cnt: int) -> None:
    """
    处理单张图片并保存结果到文件

    参数:
    ocr: CnOcr实例
    img_path: 图像文件路径
    output_file: 输出文件对象
    cnt: 当前处理的文件序号
    """
    try:
        print("***********************************")
        print(f"正在处理: {img_path}")

        # 使用OCR对图像进行识别
        result = ocr.ocr(img_path)

        # 提取文本内容
        texts = [line['text'] for line in result]

        # 输出文本到控制台
        for line in texts:
            print(line)

        # 保存结果到文件
        output_file.write(f'ID:{cnt}\n')
        output_file.write('\n'.join(texts))
        output_file.write('\n***********************************\n\n')

        print("处理完成\n")
    except Exception as e:
        print(f"处理文件时出错: {img_path}, 错误信息: {e}")


def cnocr_files(root_path: str, output_path: str,
                det_model: str = 'ch_PP-OCRv5_det',
                rec_model: str = 'densenet_lite_136-gru') -> None:
    """
    使用CnOcr库对指定目录下的所有图像文件或单个图像文件进行OCR识别，
    并将识别结果输出到指定的文件中。

    参数:
    root_path: str, 图像文件的根目录路径或单个图像文件路径。
    output_path: str, OCR识别结果的输出文件路径。
    det_model: str, 检测模型名称，默认为'ch_PP-OCRv5_det'
    rec_model: str, 识别模型名称，默认为'densenet_lite_136-gru'
    """
    # 检查根目录是否存在
    if not os.path.exists(root_path):
        print(f"错误: 路径 '{root_path}' 不存在，请检查路径是否正确。")
        return

    # 初始化CnOcr实例，指定检测和识别模型
    print(f"正在加载模型: 检测模型={det_model}, 识别模型={rec_model}")
    ocr = CnOcr(
        det_model_name=det_model,
        rec_model_name=rec_model
    )
    print("模型加载完成")

    # 打开输出文件，准备写入识别结果
    with open(output_path, 'w', encoding='utf-8') as f:
        cnt = 1

        if os.path.isfile(root_path):
            # 如果是文件，单独处理该文件
            if root_path.lower().endswith(SUPPORTED_IMAGE_FORMATS):
                process_single_image(ocr, root_path, f, cnt)
            else:
                print(f"错误: 文件 '{root_path}' 不是支持的图像格式")
                return
        elif os.path.isdir(root_path):
            # 如果是目录，遍历目录中的文件
            image_files = [f for f in os.listdir(root_path)
                           if os.path.isfile(os.path.join(root_path, f)) and
                           f.lower().endswith(SUPPORTED_IMAGE_FORMATS)]

            if not image_files:
                print(f"警告: 目录 '{root_path}' 中没有找到支持的图像文件")
                return

            print(f"找到 {len(image_files)} 个图像文件，开始处理...")

            for filename in image_files:
                img_path = os.path.join(root_path, filename)
                process_single_image(ocr, img_path, f, cnt)
                cnt += 1
        else:
            print(f"错误: '{root_path}' 既不是文件也不是目录")
            return

    print(f"OCR识别完成，文本已保存到: {output_path}")


def main():
    """主函数"""
    # 配置路径
    root_path = r"./img"
    output_path = r"output.txt"

    # 执行OCR识别
    cnocr_files(root_path, output_path)


if __name__ == '__main__':
    main()
