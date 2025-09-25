from __future__ import annotations

import random
from dataclasses import asdict
from typing import Iterable, List, Optional, Sequence

from .data import BudgetLevel, DietType, Dish, MealType


class RecommendationEngine:
    """根据条件筛选，结合历史记录做去重与随机推荐。"""

    def __init__(self, dishes: Sequence[Dish]):
        self._dishes = list(dishes)

    def filter(
        self,
        *,
        cuisine: Optional[str] = None,
        tastes: Optional[Iterable[str]] = None,
        diet: Optional[DietType] = None,
        price: Optional[BudgetLevel] = None,
        meal: Optional[MealType] = None,
        quick_only: bool = False,
    ) -> List[Dish]:
        candidates: List[Dish] = []
        for dish in self._dishes:
            if cuisine and dish.cuisine.lower() != cuisine.lower():
                continue
            if diet and dish.diet != diet:
                continue
            if price and dish.price != price:
                continue
            if meal and meal not in dish.meal:
                continue
            if quick_only and not dish.is_quick:
                continue
            if tastes:
                wanted = {t.lower() for t in tastes}
                has = {t.lower() for t in dish.taste}
                if not wanted.issubset(has):
                    continue
            candidates.append(dish)
        return candidates

    def recommend(
        self,
        *,
        history_names: Iterable[str],
        max_count: int,
        cuisine: Optional[str] = None,
        tastes: Optional[Iterable[str]] = None,
        diet: Optional[DietType] = None,
        price: Optional[BudgetLevel] = None,
        meal: Optional[MealType] = None,
        quick_only: bool = False,
        shuffle_seed: Optional[int] = None,
    ) -> List[Dish]:
        filtered = self.filter(
            cuisine=cuisine,
            tastes=tastes,
            diet=diet,
            price=price,
            meal=meal,
            quick_only=quick_only,
        )

        history_set = {h.strip() for h in history_names}
        deduped = [d for d in filtered if d.name not in history_set]

        rng = random.Random(shuffle_seed)
        rng.shuffle(deduped)

        return deduped[: max(0, max_count)]

    @staticmethod
    def to_display_row(dish: Dish) -> dict:
        record = asdict(dish)
        record["meal"] = ",".join(record["meal"])  # 展示友好
        record["taste"] = ",".join(record["taste"])  # 展示友好
        record["tags"] = ",".join(record["tags"])  # 展示友好
        return record


