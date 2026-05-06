from math import cos, sin, pi

from arcade import View as ArcadeView, draw_circle_filled, draw_text, draw_line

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

    def on_update(self, delta_time: float) -> bool | None:
        pass

    def on_draw(self) -> bool | None:
        self.clear()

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
            anchor_x="center",
            anchor_y="center",
        )
        draw_text(
            "Aqua", self.center_x, self.center_y - name_radius, anchor_x="center", anchor_y="center"
        )

        for dose in range(1, self.retort.count):
            idx = dose - 1
            angle = start_angle + delta_angle * dose
            draw_text(
                f"{self.retort.doses[dose]:.2f}",
                self.center_x + cos(angle) * dose_radius,
                self.center_y + sin(angle) * dose_radius,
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

    def on_mouse_press(self, x: int, y: int, button: int, modifiers: int) -> bool | None:
        self.retort.rotate()
