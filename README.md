# json-yaml-converter

JSON 与 YAML 互转工具。转换过程中保留中文字符，并对 YAML 使用安全加载。

## 安装

```bash
pip install PyYAML
```

## 用法

```bash
# YAML 转 JSON
python converter.py config.yaml --to json

# JSON 转 YAML 并指定输出路径
python converter.py config.json --to yaml --out config.yml
```

未指定输出路径时，结果写入与源文件同名、扩展名对应改为目标格式的文件。
