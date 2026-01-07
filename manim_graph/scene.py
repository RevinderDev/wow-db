from manim import (
    Scene,
    MobjectTable,
    BOLD,
    FadeIn,
    GrowFromCenter,
    ImageMobject,
    LaggedStart,
    Axes,
    WHITE,
    YELLOW,
    VMobject,
    Create,
    Write,
    Text,
    Tex,
    MathTex,
    UP,
    Dot,
    VGroup,
    BLACK,
    UR,
    Rectangle,
    FadeOut,
    LEFT,
    DOWN,
    BLUE,
    RIGHT,
    Table,
)
import numpy as np


class AnimatedLineGraph(Scene):
    def load_data(self):
        import csv

        with open("arenas.csv", encoding="utf-8") as csvfile:
            reader = csv.reader(csvfile)
            next(reader, None)  # skip header
            mmr = []
            ratings = []
            for row in reader:
                if row[0] == "NO":
                    continue
                mmr.append(int(row[26]))
                ratings.append(int(row[24]))
        return (mmr, ratings, list(range(0, len(mmr))))

    def add_legend(self, color, name):
        legend_text = Text(name, color=color).scale(1.2)
        legend = VGroup(legend_text)
        legend.to_edge(UP)
        return legend

    def line_scene(self, games, name, color, data):
        graph_points = [(x, y) for x, y in zip(games, data)]

        # Create the line graph, pass in the coords list
        line_graph = VMobject(stroke_color=color, stroke_width=1)
        # line_graph.set_points_smoothly(coords)

        # Create point labels and place them on the graph
        dots = VGroup()
        data_point_labels = VGroup()
        for index, (x, y) in enumerate(graph_points):
            point = Dot(self.axes.coords_to_point(x, y), color=color).scale(0.5)
            dots.add(point)

            # If last 3 games or game with lowest
            if index % 3 == 0 or index in [10, 223, 224, 225]:
                label = MathTex(f"{int(y)}").scale(0.25)
                label.next_to(self.axes.coords_to_point(x, y), UP * 0.5)
                data_point_labels.add(label)

        line_graph.set_points_as_corners([dot.get_center() for dot in dots])  # noqa
        # Animate the creation of axes and line graph
        legend = self.add_legend(color, name)
        self.play(Write(legend))
        self.play(FadeOut(legend))
        self.play(
            Write(line_graph),
            Write(data_point_labels),
            LaggedStart(*[GrowFromCenter(dot) for dot in dots], lag_ratio=0.5),
            run_time=5,
        )
        self.bring_to_front(data_point_labels)

        if color == YELLOW:
            self.play(data_point_labels[4].animate.scale(5))
            self.play(data_point_labels[4].animate.scale(0.2))
        if color == BLUE:
            self.play(data_point_labels[3].animate.scale(5))
            self.play(data_point_labels[3].animate.scale(0.2))

        self.play(data_point_labels[-1].animate.scale(5))
        self.play(data_point_labels[-1].animate.scale(0.2))

        self.play(FadeOut(data_point_labels[:-1]), FadeOut(dots))
        self.play(FadeOut(data_point_labels[-1]))

        return line_graph

    def construct(self):
        mmr, ratings, games = self.load_data()
        # Create axes
        self.axes = Axes(
            y_range=[min(mmr) - 10, max(mmr) + 10, 1],
            x_range=[0, len(mmr), 1],
            y_length=7,
            axis_config={
                "color": WHITE,
                "include_ticks": False,
            },
        )

        # Add x and y labels
        x_labels = self.axes.get_x_axis_label(Tex("Game number").scale(0.7))
        self.play(Create(self.axes), Write(x_labels))
        self.play(FadeOut(x_labels))

        mmr_line_graph = self.line_scene(games, "MMR", YELLOW, mmr)
        rating_line_graph = self.line_scene(games, "Rating", BLUE, ratings)
        everything = VGroup()
        everything.add(
            *[
                mmr_line_graph,
                rating_line_graph,
                self.axes,
            ]
        )
        self.play(everything.animate.scale(0.5))
        self.play(everything.animate.shift(3 * LEFT))

        # End scene
        self.wait(1)
        anim = self.stats_view()
        self.play(anim, FadeOut(everything))

    def stats_view(self):
        table_title = Text("Last week games", color=WHITE).scale(0.7)
        table_title.to_edge(UR)
        table_title.shift(DOWN * 0.9)
        paladin, warrior = (
            ImageMobject("64/paladin.png").scale(0.7),
            ImageMobject("64/warrior.png").scale(0.7),
        )

        mage, priest = (
            ImageMobject("64/priest.png").scale(0.7),
            ImageMobject("64/mage.png").scale(0.7),
        )

        priest1, rogue = (
            ImageMobject("64/priest.png").scale(0.7),
            ImageMobject("64/rogue.png").scale(0.7),
        )

        priest2, druid = (
            ImageMobject("64/priest.png").scale(0.7),
            ImageMobject("64/druid.png").scale(0.7),
        )

        paladin1, hunter = (
            ImageMobject("64/paladin.png").scale(0.7),
            ImageMobject("64/hunter.png").scale(0.7),
        )

        paladin2, dk = (
            ImageMobject("64/paladin.png").scale(0.7),
            ImageMobject("64/deathknight.png").scale(0.7),
        )

        table_data = [
            ["", "74 (66.2%)", "49", "25"],
            ["", "46 (58.7%)", "27", "19"],
            ["", "22 (31.8%)", "7", "15"],
            ["", "18 (77.8%)", "14", "4"],
            ["", "14 (0.0%)", "0", "14"],
            ["", "10 (70.0%)", "7", "3"],
            ["TOTAL", "226 (54.67%)", "123", "103"],
        ]

        table = (
            Table(
                table_data,
                line_config={"stroke_width": 0.75},
                include_outer_lines=True,
                col_labels=[
                    Text("Comp", weight=BOLD),
                    Text("Total", weight=BOLD),
                    Text("Wins", weight=BOLD),
                    Text("Losses", weight=BOLD),
                ],
            )
            .scale(0.3)
            .set_row_colors(*[WHITE for _ in range(7)], YELLOW)
        )

        table.next_to(table_title, DOWN)

        cell = table.get_cell((2, 1))
        paladin.move_to(cell)
        paladin.shift(np.array([-0.15, -0.025, 0]))
        warrior.next_to(paladin, RIGHT, buff=0)

        cell = table.get_cell((3, 1))
        priest.move_to(cell)
        priest.shift(np.array([-0.15, -0.025, 0]))
        mage.next_to(priest, RIGHT, buff=0)

        cell = table.get_cell((4, 1))
        priest1.move_to(cell)
        priest1.shift(np.array([-0.15, -0.025, 0]))
        rogue.next_to(priest1, RIGHT, buff=0)

        cell = table.get_cell((5, 1))
        priest2.move_to(cell)
        priest2.shift(np.array([-0.15, -0.025, 0]))
        druid.next_to(priest2, RIGHT, buff=0)

        cell = table.get_cell((6, 1))
        paladin1.move_to(cell)
        paladin1.shift(np.array([-0.15, -0.025, 0]))
        hunter.next_to(paladin1, RIGHT, buff=0)

        cell = table.get_cell((7, 1))
        paladin2.move_to(cell)
        paladin2.shift(np.array([-0.15, -0.025, 0]))
        dk.next_to(paladin2, RIGHT, buff=0)

        self.play(Write(table_title))
        self.play(
            Write(table),
            LaggedStart(*[FadeIn(paladin, warrior)], lag_ratio=0.5),
            LaggedStart(*[FadeIn(priest, mage)], lag_ratio=0.5),
            LaggedStart(*[FadeIn(priest1, rogue)], lag_ratio=0.5),
            LaggedStart(*[FadeIn(priest2, druid)], lag_ratio=0.5),
            LaggedStart(*[FadeIn(paladin1, hunter)], lag_ratio=0.5),
            LaggedStart(*[FadeIn(paladin2, dk)], lag_ratio=0.5),
        )

        self.wait(2)
        return FadeOut(
            table_title,
            table,
            paladin,
            warrior,
            priest,
            mage,
            priest1,
            rogue,
            priest2,
            druid,
            paladin1,
            hunter,
            paladin2,
            dk,
        )
