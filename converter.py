"""JSON 与 YAML 互转工具。

依赖: pip install PyYAML
"""

import argparse
import json
import os

import yaml


def main():
    parser = argparse.ArgumentParser(description="JSON 与 YAML 互转")
    parser.add_argument("source", help="源文件")
    parser.add_argument("--to", choices=["json", "yaml"], required=True)
    parser.add_argument("--out", help="输出路径")
    args = parser.parse_args()

    with open(args.source, "r", encoding="utf-8") as f:
        text = f.read()

    if args.to == "json":
        data = yaml.safe_load(text)
        result = json.dumps(data, ensure_ascii=False, indent=2)
    else:
        data = json.loads(text)
        result = yaml.safe_dump(data, allow_unicode=True, sort_keys=False)

    out = args.out or os.path.splitext(args.source)[0] + "." + (
        "json" if args.to == "json" else "yaml")
    with open(out, "w", encoding="utf-8") as f:
        f.write(result)
    print(f"已转换 -> {out}")


if __name__ == "__main__":
    main()
