"""Check a six-dimension industrial design review using the default rubric."""
from argparse import ArgumentParser
from decimal import Decimal, ROUND_HALF_UP
import re

LABELS = ("造型", "功能", "CMF", "人机工效", "用户体验", "生产工艺")
WEIGHTS = (20, 20, 15, 15, 15, 15)


def score(values):
    if len(values) != len(LABELS):
        raise ValueError("请按顺序提供六项分数。")
    total = Decimal(0)
    missing = []
    for name, value, weight in zip(LABELS, values, WEIGHTS):
        if value == "-":
            missing.append(name)
            continue
        if not re.fullmatch(r"[0-9]{1,2}(?:\.[0-9]{1,4})?", value) or Decimal(value) > 10:
            raise ValueError(f"{name}需要 0 到 10 的数值（最多四位小数），资料不足请填 -")
        total += Decimal(value) * weight
    if missing:
        return "暂不计总分，待验证项目为" + "、".join(missing)
    result = (total / 100).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
    return f"{result} / 10"


if __name__ == "__main__":
    parser = ArgumentParser(description="按顺序输入六项分数，缺项填 -")
    parser.add_argument("values", nargs=6, metavar="分数", help="、".join(LABELS))
    try:
        print(score(parser.parse_args().values))
    except ValueError as exc:
        parser.error(str(exc))
