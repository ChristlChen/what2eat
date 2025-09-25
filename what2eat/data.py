from __future__ import annotations

from dataclasses import dataclass
from typing import List, Literal, Optional


DietType = Literal["none", "vegetarian", "vegan"]
BudgetLevel = Literal["cheap", "medium", "expensive"]
MealType = Literal["breakfast", "lunch", "dinner", "snack"]


@dataclass(frozen=True)
class Dish:
    name: str
    cuisine: str  # 菜系/类型，例如 Chinese, Japanese, Western
    taste: List[str]  # 口味标签，例如 spicy, sour, sweet, light
    diet: DietType  # 饮食限制
    price: BudgetLevel  # 价格档位
    meal: List[MealType]  # 适合的餐次
    is_quick: bool  # 是否快速（~15 分钟内可得或可做）
    tags: List[str]  # 其它标签：noodle, rice, soup, grill 等


def get_sample_dishes() -> List[Dish]:
    """提供一组内置示例，足以演示筛选与推荐逻辑。

    真实项目可改为：
    - 从本地 YAML/JSON 读取
    - 从网络/数据库加载
    """

    return [
        Dish(
            name="番茄鸡蛋面",
            cuisine="Chinese",
            taste=["light", "umami"],
            diet="none",
            price="cheap",
            meal=["breakfast", "lunch", "dinner"],
            is_quick=True,
            tags=["noodle", "homey"],
        ),
        Dish(
            name="鱼香茄子（素）",
            cuisine="Chinese",
            taste=["sweet", "sour", "umami"],
            diet="vegetarian",
            price="medium",
            meal=["lunch", "dinner"],
            is_quick=False,
            tags=["stirfry", "eggplant"],
        ),
        Dish(
            name="麻婆豆腐（素）",
            cuisine="Chinese",
            taste=["spicy", "umami"],
            diet="vegetarian",
            price="medium",
            meal=["lunch", "dinner"],
            is_quick=True,
            tags=["tofu", "stirfry"],
        ),
        Dish(
            name="清炒素什锦",
            cuisine="Chinese",
            taste=["light", "fresh"],
            diet="vegetarian",
            price="medium",
            meal=["lunch", "dinner"],
            is_quick=True,
            tags=["stirfry", "vegetable"],
        ),
        Dish(
            name="宫保鸡丁",
            cuisine="Chinese",
            taste=["spicy", "sweet", "umami"],
            diet="none",
            price="medium",
            meal=["lunch", "dinner"],
            is_quick=False,
            tags=["stirfry"],
        ),
        Dish(
            name="麻辣香锅",
            cuisine="Chinese",
            taste=["spicy", "numbing", "umami"],
            diet="none",
            price="expensive",
            meal=["lunch", "dinner"],
            is_quick=False,
            tags=["hotpot"],
        ),
        Dish(
            name="清炒时蔬",
            cuisine="Chinese",
            taste=["light"],
            diet="vegan",
            price="cheap",
            meal=["lunch", "dinner"],
            is_quick=True,
            tags=["stirfry", "vegetable"],
        ),
        Dish(
            name="日式咖喱饭",
            cuisine="Japanese",
            taste=["mild", "sweet", "umami"],
            diet="none",
            price="medium",
            meal=["lunch", "dinner"],
            is_quick=False,
            tags=["rice"],
        ),
        Dish(
            name="味噌汤",
            cuisine="Japanese",
            taste=["umami", "light"],
            diet="vegetarian",
            price="cheap",
            meal=["breakfast", "lunch", "dinner"],
            is_quick=True,
            tags=["soup"],
        ),
        Dish(
            name="意大利番茄意面",
            cuisine="Western",
            taste=["umami", "sour"],
            diet="vegan",
            price="cheap",
            meal=["lunch", "dinner"],
            is_quick=True,
            tags=["noodle", "pasta"],
        ),
        Dish(
            name="凯撒鸡肉沙拉",
            cuisine="Western",
            taste=["fresh", "umami"],
            diet="none",
            price="medium",
            meal=["lunch", "dinner"],
            is_quick=True,
            tags=["salad"],
        ),
        Dish(
            name="牛肉汉堡",
            cuisine="Western",
            taste=["umami", "juicy"],
            diet="none",
            price="medium",
            meal=["lunch", "dinner"],
            is_quick=True,
            tags=["burger"],
        ),
        Dish(
            name="沙县拌面",
            cuisine="Chinese",
            taste=["savory", "garlic"],
            diet="none",
            price="cheap",
            meal=["lunch", "dinner"],
            is_quick=True,
            tags=["noodle", "street"],
        ),
    ]


