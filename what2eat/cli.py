from __future__ import annotations

import argparse
from typing import List, Optional

from .data import BudgetLevel, DietType, MealType, get_sample_dishes
from .engine import RecommendationEngine
from .history import append_history, read_history_names, reset_history


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="what2eat",
        description="今天吃什么：一个轻量命令行推荐器",
    )

    sub = parser.add_subparsers(dest="command", required=True)

    # recommend 子命令
    p_rec = sub.add_parser("recommend", help="根据条件推荐菜品")
    p_rec.add_argument("--cuisine", type=str, help="菜系，如 Chinese/Japanese/Western")
    p_rec.add_argument(
        "--taste",
        action="append",
        help="可多次指定口味，如 --taste spicy --taste sweet",
    )
    p_rec.add_argument(
        "--diet",
        choices=["none", "vegetarian", "vegan"],
        help="饮食限制",
    )
    p_rec.add_argument(
        "--price",
        choices=["cheap", "medium", "expensive"],
        help="预算档位",
    )
    p_rec.add_argument(
        "--meal",
        choices=["breakfast", "lunch", "dinner", "snack"],
        help="餐次",
    )
    p_rec.add_argument("--quick", action="store_true", help="仅推荐快速获取/制作的食物")
    p_rec.add_argument("--count", type=int, default=3, help="推荐数量，默认 3")
    p_rec.add_argument(
        "--no-repeat-days",
        type=int,
        default=3,
        help="避免最近 N 天内吃过的，默认 3",
    )
    p_rec.add_argument("--seed", type=int, help="随机种子，方便复现推荐结果")

    # eat 子命令：确认今天吃了什么，写入历史
    p_eat = sub.add_parser("eat", help="记录已选择的菜品名称到历史")
    p_eat.add_argument("name", type=str, help="菜品名称")

    # history 子命令
    p_hist = sub.add_parser("history", help="查看或管理历史记录")
    p_hist.add_argument("--days", type=int, help="仅显示最近 N 天")
    p_hist.add_argument("--reset", action="store_true", help="清空历史记录")

    return parser


def _print_table(rows: List[dict]) -> None:
    if not rows:
        print("未找到符合条件的推荐。")
        return
    # 简易表格输出，避免依赖第三方库
    headers = ["name", "cuisine", "taste", "diet", "price", "meal", "is_quick", "tags"]
    # 计算列宽
    col_width = {h: max(len(h), max(len(str(r.get(h, ""))) for r in rows)) for h in headers}
    def line(sep_left: str, sep_mid: str, sep_right: str, fill: str) -> str:
        parts = [fill * (col_width[h] + 2) for h in headers]
        return sep_left + (sep_mid.join(parts)) + sep_right
    def row(values: List[str]) -> str:
        cells = [f" {v}{' ' * (col_width[h] - len(v))} " for v, h in zip(values, headers)]
        return "|" + "|".join(cells) + "|"
    print(line("+", "+", "+", "-"))
    print(row(headers))
    print(line("+", "+", "+", "-"))
    for r in rows:
        values = [str(r.get(h, "")) for h in headers]
        print(row(values))
    print(line("+", "+", "+", "-"))


def handle_recommend(args: argparse.Namespace) -> int:
    engine = RecommendationEngine(get_sample_dishes())
    history = read_history_names(within_days=args.no_repeat_days)
    dishes = engine.recommend(
        history_names=history,
        max_count=args.count,
        cuisine=args.cuisine,
        tastes=args.taste,
        diet=args.diet,  # type: ignore[arg-type]
        price=args.price,  # type: ignore[arg-type]
        meal=args.meal,  # type: ignore[arg-type]
        quick_only=args.quick,
        shuffle_seed=args.seed,
    )
    rows = [engine.to_display_row(d) for d in dishes]
    _print_table(rows)
    return 0


def handle_eat(args: argparse.Namespace) -> int:
    append_history(args.name)
    print(f"已记录：{args.name}")
    return 0


def handle_history(args: argparse.Namespace) -> int:
    if args.reset:
        reset_history()
        print("历史记录已清空。")
        return 0
    names = read_history_names(within_days=args.days)
    if not names:
        print("暂无历史记录。")
    else:
        for n in names:
            print(n)
    return 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    if args.command == "recommend":
        return handle_recommend(args)
    if args.command == "eat":
        return handle_eat(args)
    if args.command == "history":
        return handle_history(args)
    parser.print_help()
    return 1


if __name__ == "__main__":  # 允许直接运行 cli.py 调试
    raise SystemExit(main())


