from math import cos, sin, atan2, pi
import re

from arcade import View as ArcadeView, draw_circle_filled, draw_circle_outline, draw_text

from alchemy.brewing import ArcaneRetort, InventoryItem
from alchemy.io import load_ingredients

# TODO: make actual Shop object somewhere and reference that
INGREDIENTS = load_ingredients(r"alchemy\data\ingredients.json")
SUPPLIES = tuple(InventoryItem(ingredient, 1.0) for ingredient in INGREDIENTS)


class Game(ArcadeView):
    def __init__(self) -> None:
        super().__init__()
        self.retort: ArcaneRetort = ArcaneRetort(SUPPLIES)
        self.retort.shuffle_doses()
        self.mouse_loc: tuple[float, float] = (0.0, 0.0)
        self.selected: int | None = None

    def on_update(self, delta_time: float) -> bool | None:
        mx, my = self.mouse_loc[0] - self.center_x, self.mouse_loc[1] - self.center_y
        if (mx**2 + my**2) > 240**2:
            self.selected = None
            return
        angle = atan2(my, -mx) + pi / 2.0
        if angle < 0.0:
            angle += 2.0 * pi

        selection = int(round(angle * self.retort.count / (2.0 * pi))) % self.retort.count

        self.selected = selection
        pass

    def on_draw(self) -> bool | None:
        self.clear()
        draw_text(str(self.selected), 5.0, 5.0)

        dose_radius = 60.0
        name_radius = 180.0
        mark_radius = 240.0
        start_angle = -pi / 2  # start from the bottom as water is idx 0 and is always at the bottom
        delta_angle = 2.0 * pi / self.retort.count

        draw_circle_filled(self.center_x, self.center_y, 30, (255, 255, 255))
        draw_circle_filled(
            self.center_x + cos(start_angle + self.retort.rotations * delta_angle) * mark_radius,
            self.center_y + sin(start_angle + self.retort.rotations * delta_angle) * mark_radius,
            15,
            (255, 255, 255),
        )
        draw_text(
            f"{self.retort.doses[0]:.2f}",
            self.center_x,
            self.center_y - dose_radius,
            color=(125, 125, 125) if self.retort.actions[0] else (255, 255, 255),
            anchor_x="center",
            anchor_y="center",
        )
        draw_text(
            "Aqua", self.center_x, self.center_y - name_radius, anchor_x="center", anchor_y="center"
        )
        if self.selected is not None:
            draw_circle_outline(
                self.center_x + cos(start_angle - self.selected * delta_angle) * dose_radius,
                self.center_y + sin(start_angle - self.selected * delta_angle) * dose_radius,
                20.0,
                (255, 255, 255),
                3,
            )

        for dose in range(1, self.retort.count):
            idx = dose - 1
            angle = start_angle - delta_angle * dose
            draw_text(
                f"{self.retort.doses[dose]:.2f}",
                self.center_x + cos(angle) * dose_radius,
                self.center_y + sin(angle) * dose_radius,
                color=(125, 125, 125) if self.retort.actions[dose] else (255, 255, 255),
                anchor_x="center",
                anchor_y="center",
            )
            draw_text(
                SUPPLIES[idx].ingredient.name,
                self.center_x + cos(angle) * name_radius,
                self.center_y + sin(angle) * name_radius,
                anchor_x="center",
                anchor_y="center",
            )

        for i in range(5):
            mod = self.retort.result[i]
            draw_text(f"{mod:.2f}", 5.0, self.height - 5.0 - i * 15.0, anchor_y="top")

    def on_mouse_press(self, x: int, y: int, button: int, modifiers: int) -> bool | None:
        if self.selected is None:
            return
        self.retort.select(self.selected)

    def on_mouse_motion(self, x: int, y: int, dx: int, dy: int) -> bool | None:
        self.mouse_loc = (x, y)
