from __future__ import annotations

from flask import Flask, render_template, request, redirect, url_for, flash
from typing import Optional

from .data import get_sample_dishes
from .engine import RecommendationEngine
from .history import append_history, read_history_names


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = "what2eat-secret-key"

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.post("/recommend")
    def recommend():
        cuisine = request.form.get("cuisine") or None
        tastes_raw = request.form.getlist("taste")
        tastes = [t for t in tastes_raw if t]
        diet = request.form.get("diet") or None
        price = request.form.get("price") or None
        meal = request.form.get("meal") or None
        quick = request.form.get("quick") == "on"
        count = int(request.form.get("count") or 3)
        no_repeat_days = int(request.form.get("no_repeat_days") or 3)
        seed: Optional[int] = request.form.get("seed")
        seed = int(seed) if seed else None

        engine = RecommendationEngine(get_sample_dishes())
        history = read_history_names(within_days=no_repeat_days)
        dishes = engine.recommend(
            history_names=history,
            max_count=count,
            cuisine=cuisine,
            tastes=tastes or None,
            diet=diet,  # type: ignore[arg-type]
            price=price,  # type: ignore[arg-type]
            meal=meal,  # type: ignore[arg-type]
            quick_only=quick,
            shuffle_seed=seed,
        )
        rows = [engine.to_display_row(d) for d in dishes]
        return render_template("index.html", rows=rows, form=request.form)

    @app.post("/eat")
    def eat():
        name = request.form.get("name")
        if name:
            append_history(name)
            flash(f"已记录：{name}")
        return redirect(url_for("index"))

    return app


def main() -> int:
    app = create_app()
    app.run(host="127.0.0.1", port=5000, debug=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


