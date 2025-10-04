from manim import *
import numpy as np

class BanditIntroSlower(Scene):
    def construct(self):
        # 1. Header: Bandit Arms and Reward Means
        header1 = Text("Bandit Arms and Reward Means", font_size=36).to_edge(UP)
        self.play(FadeIn(header1))
        rewards_group = VGroup(*[
            MathTex(r"\mu_{%d}" % (i+1)).shift(UP*0.7 + RIGHT*1.7*(i-1.5))
            for i in range(4)
        ])
        action_circles = VGroup(*[
            Circle(radius=0.4).set_fill(BLUE, opacity=0.5).set_stroke(BLUE_E).shift(RIGHT*1.7*(i-1.5))
            for i in range(4)
        ])
        action_labels2 = VGroup(*[
            MathTex(f"a_{i+1}").move_to(action_circles[i])
            for i in range(4)
        ])
        self.play(FadeIn(action_circles), Write(action_labels2))
        self.wait(0.8)
        self.play(Write(rewards_group))
        self.wait(1.5)
        self.play(FadeOut(VGroup(action_circles, action_labels2, rewards_group)))
        self.play(FadeOut(header1))
        self.wait(0.5)

        # 2. Header: Empirical Mean from Samples
        header = Text("Empirical Mean Calculation from Samples", font_size=34).to_edge(UP)
        self.play(FadeIn(header))

        mu = 0.5
        sigma = 1
        n_samples = 10
        np.random.seed(42)
        samples = np.random.normal(mu, sigma, n_samples)
        means = np.cumsum(samples) / np.arange(1, n_samples + 1)

        # Bell curve at the top
        axes = Axes(
            x_range=[-1, 2, 0.5],
            y_range=[0, 0.5, 0.1],
            x_length=6, y_length=1.2
        ).shift(UP * 1.6)
        bell_curve = axes.plot(
            lambda x: (1 / np.sqrt(2 * np.pi * sigma ** 2)) * np.exp(-0.5 * ((x - mu) / sigma) ** 2),
            color=PURPLE
        )
        dist_formula = MathTex(r"X_t \sim \mathcal{N}(0.5,\ 1^2)").next_to(axes, UP)
        self.play(Create(axes), Create(bell_curve), Write(dist_formula))
        self.wait(0.4)

        # Number line at bottom
        number_line = NumberLine(
            x_range=[-1, 2, 0.5],
            length=7,
            include_numbers=True
        ).to_edge(DOWN)
        self.play(Create(number_line))
        mu_dot = Dot(number_line.n2p(mu), color=YELLOW)
        mu_label = MathTex(r"\mu").next_to(mu_dot, UP)
        self.play(FadeIn(mu_dot), Write(mu_label))

        sample_dots = []
        sample_labels = []

        for i in range(n_samples):
            # 1. Draw new reward sample from bell curve
            x_val = samples[i]
            bell_y = (1 / np.sqrt(2 * np.pi * sigma ** 2)) * np.exp(-0.5 * ((x_val - mu) / sigma) ** 2)
            dot_bell = Dot(axes.c2p(x_val, bell_y), color=BLUE)
            self.play(GrowFromCenter(dot_bell), run_time=0.3)
            # Move dot to the right
            target_x = 4.3
            target_y = 2.5
            self.play(dot_bell.animate.move_to([target_x, target_y, 0]), run_time=0.5)
            sample_dots.append(dot_bell)
            # Show value as label
            sample_text = MathTex(f"{x_val:.2f}").scale(0.6).next_to(dot_bell, UP, buff=0.07)
            self.play(FadeIn(sample_text), run_time=0.15)
            sample_labels.append(sample_text)

            # 2. Empirical mean formula
            terms = "+".join([f"{samples[j]:.2f}" for j in range(i + 1)])
            formula_tex = MathTex(
                r"\hat\mu = \frac{" + terms + r"}{" + f"{i+1}" + r"}"
            ).to_edge(LEFT).shift(DOWN * 0.6)
            self.play(Write(formula_tex))
            self.wait(0.4)
            self.play(FadeOut(formula_tex))
            self.wait(0.15)

            # 3. Fade out reward dot and label
            self.play(FadeOut(dot_bell), FadeOut(sample_text))

            # 4. Empirical mean on number line
            emp_mean = means[i]
            mean_dot = Dot(number_line.n2p(emp_mean), color=RED)
            mean_label = MathTex(r"\hat\mu").next_to(mean_dot, UP)
            n_label = Text(f"n={i+1}", font_size=28).next_to(mean_dot, DOWN)
            self.play(FadeIn(mean_dot), FadeIn(mean_label), FadeIn(n_label), run_time=0.4)
            self.wait(0.6)
            self.play(FadeOut(mean_dot), FadeOut(mean_label), FadeOut(n_label), run_time=0.25)

        # Fade out everything at end
        self.wait(0.4)
        self.play(
            *[FadeOut(mob) for mob in [*sample_dots, *sample_labels, mu_dot, mu_label, number_line, axes, bell_curve, dist_formula, header]]
        )
        self.wait(0.2)

        # 3. Header: Sub-Gaussian Concentration Bound
        header3 = Text("Sub-Gaussian Concentration Bound", font_size=36).to_edge(UP)
        self.play(FadeIn(header3))
        formula = MathTex(
            r"\mathbb{P}\left(\hat\mu \geq \mu+\varepsilon\right) \leq \exp\left(-\frac{n\varepsilon^2}{2\sigma^2}\right)"
        ).to_edge(UP, buff=1.5)
        self.play(Write(formula))
        self.wait(1.2)

        axes1 = Axes(
            x_range=[0, 40, 5], y_range=[0, 1, 0.1],
            x_length=6, y_length=3.5,
            axis_config={"include_tip": False}
        ).shift(LEFT*3 + DOWN*0.5)
        epsilon = 0.5
        sigma = 1
        graph1 = axes1.plot(
            lambda n: np.exp(-n * epsilon**2 / (2 * sigma**2)),
            x_range=[0, 40], color=BLUE
        )
        label1 = MathTex(r"\varepsilon=0.5,\ \sigma=1").next_to(axes1, UP)
        axes1_labels = axes1.get_axis_labels(
            MathTex("n")
        )
        self.play(Create(axes1), Write(axes1_labels), FadeIn(label1))
        self.play(Create(graph1), run_time=2)
        self.wait(1)
        self.play(FadeOut(VGroup(axes1, axes1_labels, label1, graph1)))

        axes2 = Axes(
            x_range=[0, 2, 0.2], y_range=[0, 1, 0.1],
            x_length=6, y_length=3.5,
            axis_config={"include_tip": False}
        ).shift(RIGHT*3 + DOWN*0.5)
        n = 20
        graph2 = axes2.plot(
            lambda eps: np.exp(-n * eps**2 / (2 * sigma**2)),
            x_range=[0, 2], color=GREEN
        )
        label2 = MathTex(r"n=20,\ \sigma=1").next_to(axes2, UP)
        axes2_labels = axes2.get_axis_labels(
            MathTex(r"\varepsilon")
        )
        self.play(Create(axes2), Write(axes2_labels), FadeIn(label2))
        self.play(Create(graph2), run_time=2)
        self.wait(1.5)
        self.play(FadeOut(VGroup(axes2, axes2_labels, label2, graph2, formula)))
        self.play(FadeOut(header3))
        self.wait(0.3)

        # 4. Header: Regret and Gaps
        header4 = Text("Regret and Suboptimality Gap", font_size=36).to_edge(UP)
        self.play(FadeIn(header4))
        regret = MathTex(
            r"R_T = \sum_{t=1}^T \left(\mu^* - \mathbb{E}[X_{a_{n_t}}]\right)"
        ).scale(1.1)
        self.play(Write(regret))
        self.wait(1.5)
        self.play(FadeOut(regret))
        self.wait(0.5)

        subopt_gap = MathTex(r"\Delta_a = \mu^* - \mu_a").scale(1.3)
        self.play(Write(subopt_gap))
        self.wait(1.5)
        self.play(FadeOut(subopt_gap))
        self.wait(0.5)

        per_round = MathTex(
            r"\text{Regret per round:}\quad \mu^* - \mathbb{E}[X_{a_{n_t}}]"
        ).scale(1.2)
        self.play(Write(per_round))
        box = SurroundingRectangle(per_round, color=YELLOW, buff=0.3)
        self.play(Create(box))
        self.wait(2)
        self.play(FadeOut(VGroup(per_round, box)))
        self.play(FadeOut(header4))
        self.wait(0.5)

        #regret decomposition
        # Set arm means (arbitrary)
        ARM_MEANS = [0.5, 0.8, 0.3]  # Means for a1, a2, a3
        ARM_COLORS = [BLUE, GREEN, RED]

        # Sequence of pulls (indices)
        PULL_SEQUENCE = [0, 1, 2, 1, 0, 1]  # a1, a2, a3, a2, a1, a2

        # Rewards - you can fix them for deterministic output
        np.random.seed(42)
        REWARDS = [np.random.normal(ARM_MEANS[arm], 0.1) for arm in PULL_SEQUENCE]

        # Find the best mean
        MU_STAR = max(ARM_MEANS)

        # Compute delta_a for each arm in pull sequence
        DELTAS = [MU_STAR - ARM_MEANS[arm] for arm in PULL_SEQUENCE]

        # --- MAIN FIX: wrap all math in $...$ for Tex! ---
        headers = [
            r"\text{Round } $t$",
            r"$\mu_a$",
            r"\text{Reward}",
            r"$\Delta_a$"
        ]
        # -----------------------------------------------

        # Data for the table
        rounds = list(range(1, len(PULL_SEQUENCE)+1))
        means = [f"{ARM_MEANS[arm]:.2f}" for arm in PULL_SEQUENCE]
        rewards = [f"{reward:.2f}" for reward in REWARDS]
        deltas = [f"{delta:.2f}" for delta in DELTAS]
        deltas_init = [""]*len(PULL_SEQUENCE)
        table_data = [
            [str(t), mu, r, d]
            for t, mu, r, d in zip(rounds, means, rewards, deltas_init)
        ]
        table = Table(
            table_data,
            col_labels=[Tex(h) for h in headers],  # <--- FIXED LINE
            include_outer_lines=True,
            top_left_entry=None,
        ).scale(0.9).to_edge(UP)

        self.add(table)

        # Highlight the third column (Reward)
        reward_highlight = SurroundingRectangle(table.get_columns()[2], color=YELLOW, buff=0.1)
        self.play(Create(reward_highlight))
        self.wait(2)
        self.play(FadeOut(reward_highlight))

        # Highlight the second column (Mean), and keep it highlighted
        mean_highlight = SurroundingRectangle(table.get_columns()[1], color=ORANGE, buff=0.1)
        self.play(Create(mean_highlight))
        self.wait(1)

        # Add the 4th column ($\Delta_a$) values, color by arm
        delta_col = table.get_columns()[3]
        for i, cell in enumerate(delta_col):
            if i < len(PULL_SEQUENCE):
                arm = PULL_SEQUENCE[i]
                delta_tex = MathTex(f"{DELTAS[i]:.2f}").set_color(ARM_COLORS[arm])
                self.play(Transform(cell, delta_tex), run_time=0.4)
        self.wait(1.5)

        self.play(FadeOut(mean_highlight))

        regret_text = MathTex(
            r"\text{Per-round regret} = \Delta_a = \mu^* - \mu_a"
        ).next_to(table, DOWN, buff=1).scale(0.9)
        self.play(Write(regret_text))
        self.wait(1.5)

        group_labels = ["a_1", "a_2", "a_3"]
        groups = [[] for _ in range(3)]
        for i, arm in enumerate(PULL_SEQUENCE):
            groups[arm].append(i)

        group_rects = []
        sum_terms = []
        for arm, indices in enumerate(groups):
            if indices:
                first, last = indices[0], indices[-1]
                cell_group = VGroup(*[table.get_columns()[3][i] for i in indices])
                rect = SurroundingRectangle(cell_group, color=ARM_COLORS[arm], buff=0.1)
                group_rects.append(rect)
                self.play(Create(rect), run_time=0.5)

                arm_label = MathTex(group_labels[arm]).set_color(ARM_COLORS[arm]).scale(0.8)
                group_sum = MathTex(
                    r"\sum", 
                    MathTex(group_labels[arm]).set_color(ARM_COLORS[arm]),
                    r":\quad" + "+".join([f"{DELTAS[i]:.2f}" for i in indices]) +
                    f" = {sum([DELTAS[i] for i in indices]):.2f}"
                ).set_color(ARM_COLORS[arm]).scale(0.75)
                group_sum.next_to(rect, RIGHT, buff=0.15)
                sum_terms.append(group_sum)
                self.play(Write(group_sum), run_time=0.5)
        self.wait(2)

        total_regret = sum(DELTAS)
        total_text = MathTex(
            r"\text{Total regret} = ", 
            "+".join([f"{d:.2f}" for d in DELTAS]),
            f"= {total_regret:.2f}"
        ).set_color(PURPLE).next_to(regret_text, DOWN, buff=0.8).scale(1.0)
        self.play(Write(total_text))
        self.wait(3)

        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob is not total_text],
            total_text.animate.move_to(ORIGIN)
        )
        self.wait(2)

class TestSection(Scene):
    def construct(self):
        #regret decomposition
        # Set arm means (arbitrary)
        ARM_MEANS = [0.5, 0.8, 0.3]  # Means for a1, a2, a3
        ARM_COLORS = [BLUE, GREEN, RED]

        # Sequence of pulls (indices)
        PULL_SEQUENCE = [0, 1, 2, 1, 0, 1]  # a1, a2, a3, a2, a1, a2

        # Rewards - you can fix them for deterministic output
        np.random.seed(42)
        REWARDS = [np.random.normal(ARM_MEANS[arm], 0.1) for arm in PULL_SEQUENCE]

        # Find the best mean
        MU_STAR = max(ARM_MEANS)

        # Compute delta_a for each arm in pull sequence
        DELTAS = [MU_STAR - ARM_MEANS[arm] for arm in PULL_SEQUENCE]

        # --- MAIN FIX: wrap all math in $...$ for Tex! ---
        headers = [
            r"\text{Round } $t$",
            r"$\mu_a$",
            r"\text{Reward}",
            r"$\Delta_a$"
        ]
        # -----------------------------------------------

        # Data for the table
        rounds = list(range(1, len(PULL_SEQUENCE)+1))
        means = [f"{ARM_MEANS[arm]:.2f}" for arm in PULL_SEQUENCE]
        rewards = [f"{reward:.2f}" for reward in REWARDS]
        deltas = [f"{delta:.2f}" for delta in DELTAS]
        deltas_init = [""]*len(PULL_SEQUENCE)
        table_data = [
            [str(t), mu, r, d]
            for t, mu, r, d in zip(rounds, means, rewards, deltas_init)
        ]
        table = Table(
            table_data,
            col_labels=[Tex(h) for h in headers],  # <--- FIXED LINE
            include_outer_lines=True,
            top_left_entry=None,
        ).scale(0.9).to_edge(UP)

        self.add(table)

        # Highlight the third column (Reward)
        reward_highlight = SurroundingRectangle(table.get_columns()[2], color=YELLOW, buff=0.1)
        self.play(Create(reward_highlight))
        self.wait(2)
        self.play(FadeOut(reward_highlight))

        # Highlight the second column (Mean), and keep it highlighted
        mean_highlight = SurroundingRectangle(table.get_columns()[1], color=ORANGE, buff=0.1)
        self.play(Create(mean_highlight))
        self.wait(1)

        # Add the 4th column ($\Delta_a$) values, color by arm
        delta_col = table.get_columns()[3]
        for i, cell in enumerate(delta_col):
            if i < len(PULL_SEQUENCE):
                arm = PULL_SEQUENCE[i]
                delta_tex = MathTex(f"{DELTAS[i]:.2f}").set_color(ARM_COLORS[arm])
                self.play(Transform(cell, delta_tex), run_time=0.4)
        self.wait(1.5)

        self.play(FadeOut(mean_highlight))

        regret_text = MathTex(
            r"\text{Per-round regret} = \Delta_a = \mu^* - \mu_a"
        ).next_to(table, DOWN, buff=1).scale(0.9)
        self.play(Write(regret_text))
        self.wait(1.5)

        group_labels = ["a_1", "a_2", "a_3"]
        groups = [[] for _ in range(3)]
        for i, arm in enumerate(PULL_SEQUENCE):
            groups[arm].append(i)

        group_rects = []
        sum_terms = []
        for arm, indices in enumerate(groups):
            if indices:
                first, last = indices[0], indices[-1]
                cell_group = VGroup(*[table.get_columns()[3][i] for i in indices])
                rect = SurroundingRectangle(cell_group, color=ARM_COLORS[arm], buff=0.1)
                group_rects.append(rect)
                self.play(Create(rect), run_time=0.5)

                arm_label = MathTex(group_labels[arm]).set_color(ARM_COLORS[arm]).scale(0.8)
                group_sum = MathTex(
                    r"\sum",
                    MathTex(group_labels[arm]).set_color(ARM_COLORS[arm]),
                    r":\quad" + "+".join([f"{DELTAS[i]:.2f}" for i in indices]) +
                    f" = {sum([DELTAS[i] for i in indices]):.2f}"
                ).set_color(ARM_COLORS[arm]).scale(0.75)
                group_sum.next_to(rect, RIGHT, buff=0.15)
                sum_terms.append(group_sum)
                self.play(Write(group_sum), run_time=0.5)
        self.wait(2)

        total_regret = sum(DELTAS)
        total_text = MathTex(
            r"\text{Total regret} = ",
            "+".join([f"{d:.2f}" for d in DELTAS]),
            f"= {total_regret:.2f}"
        ).set_color(PURPLE).next_to(regret_text, DOWN, buff=0.8).scale(1.0)
        self.play(Write(total_text))
        self.wait(3)

        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob is not total_text],
            total_text.animate.move_to(ORIGIN)
        )
        self.wait(2)
