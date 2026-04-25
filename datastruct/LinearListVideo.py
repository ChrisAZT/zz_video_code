from manim import *

class LinearListVideo(Scene):
    def construct(self):
        self.scene1_intro()
        self.scene2_problem()
        self.scene3_definition()
        self.scene4_sequence()
        self.scene5_comparison()
        self.scene6_insertion()
        self.scene7_complexity()
        self.scene8_conclusion()

    def scene1_intro(self):
        t1 = Tex("Data ")
        t2 = Tex("Structures ")
        t3 = Tex("Shape Computation")
        title_group = VGroup(t1, t2, t3).arrange(RIGHT)

        self.play(FadeIn(title_group), run_time=2)
        self.wait(1)

        self.play(
            FadeOut(t1),
            FadeOut(t3),
            t2.animate.move_to(ORIGIN).scale(1.5).set_color(YELLOW),
            run_time=2
        )
        self.wait(2)

        self.wait(1)
        self.clear()

    def scene2_problem(self):
        nums = [3, 7, 2, 9, 5]
        left_group = VGroup(*[MathTex(str(n)) for n in nums])
        left_group.arrange(RIGHT, buff=0.5).shift(LEFT * 3)

        right_group = VGroup(*[MathTex(str(n)) for n in nums])
        offsets = [UP*1 + LEFT*0.5, DOWN*1 + RIGHT*0.5, UP*0.5 + RIGHT*1.5, DOWN*0.5 + LEFT*1.5, ORIGIN]
        for i, m in enumerate(right_group):
            m.move_to(RIGHT * 3 + offsets[i])

        self.play(LaggedStart(*[FadeIn(m, shift=UP) for m in left_group], lag_ratio=0.3), run_time=3)
        self.wait(1)

        self.play(LaggedStart(*[FadeIn(m, shift=DOWN) for m in right_group], lag_ratio=0.3), run_time=3)
        self.wait(2)

        self.wait(1)
        self.clear()

    def scene3_definition(self):
        title = MathTex("L = (a_1, a_2, \\dots, a_n)").shift(UP * 2)
        self.play(Write(title), run_time=2)
        self.wait(1)

        nodes = VGroup(*[VGroup(Circle(radius=0.4, color=BLUE), MathTex(f"a_{i+1}")) for i in range(4)])
        nodes.arrange(RIGHT, buff=1.5).shift(DOWN * 0.5)

        self.play(LaggedStart(*[Create(n) for n in nodes], lag_ratio=0.3), run_time=3)
        self.wait(1)

        arrows = VGroup()
        for i in range(3):
            arrow = Arrow(start=nodes[i].get_right(), end=nodes[i+1].get_left(), buff=0.1)
            arrows.add(arrow)

        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3), run_time=3)
        self.wait(1)

        self.wait(1)
        self.clear()

    def scene4_sequence(self):
        formula = MathTex("a_i \\rightarrow a_{i+1}").shift(UP * 2)
        self.play(Write(formula), run_time=2)
        self.wait(0.5)

        nodes = VGroup(*[VGroup(Circle(radius=0.4, color=GREEN), MathTex(f"a_{i}")) for i in range(1, 6)])
        nodes.arrange(RIGHT, buff=1.0)

        self.play(Create(nodes[0]), run_time=1.5)

        for i in range(4):
            arrow = Arrow(start=nodes[i].get_right(), end=nodes[i+1].get_left(), buff=0.1)
            self.play(
                GrowArrow(arrow),
                Create(nodes[i+1]),
                run_time=1.5
            )

        self.wait(1)

        self.wait(1)
        self.clear()

    def scene5_comparison(self):
        seq_title = Tex("Sequential List").shift(UP*2 + LEFT*3)
        seq_boxes = VGroup(*[Rectangle(width=0.8, height=0.8) for _ in range(4)])
        seq_boxes.arrange(RIGHT, buff=0)
        seq_labels = VGroup(*[MathTex(f"a_{i+1}") for i in range(4)])
        seq_indices = VGroup(*[MathTex(str(i)).scale(0.6) for i in range(4)])

        for i in range(4):
            seq_labels[i].move_to(seq_boxes[i].get_center())
            seq_indices[i].next_to(seq_boxes[i], DOWN, buff=0.2)

        seq_group = VGroup(seq_boxes, seq_labels, seq_indices).next_to(seq_title, DOWN, buff=1)

        link_title = Tex("Linked List").shift(UP*2 + RIGHT*3)
        link_nodes = VGroup(*[VGroup(Rectangle(width=0.6, height=0.6), MathTex(f"a_{i+1}").scale(0.8)) for i in range(3)])
        for n in link_nodes:
            n[1].move_to(n[0].get_center())
        link_nodes.arrange(RIGHT, buff=1.2).next_to(link_title, DOWN, buff=1.2)

        link_arrows = VGroup(*[Arrow(start=link_nodes[i].get_right(), end=link_nodes[i+1].get_left(), buff=0.1) for i in range(2)])
        link_group = VGroup(link_nodes, link_arrows)

        # Animations
        self.play(Write(seq_title), Create(seq_group), run_time=5)
        self.wait(1)
        self.play(Write(link_title), Create(link_group), run_time=5)
        self.wait(1)

        self.play(seq_boxes.animate.set_color(YELLOW), run_time=2)
        self.play(link_arrows.animate.set_color(YELLOW), run_time=2)
        self.wait(2)

        self.wait(1)
        self.clear()

    def scene6_insertion(self):
        seq_boxes = VGroup(*[Rectangle(width=0.8, height=0.8) for _ in range(4)]).arrange(RIGHT, buff=0)

        seq_labels = VGroup(*[MathTex(c) for c in ["A", "B", "C"]])
        for i in range(3):
            seq_labels[i].move_to(seq_boxes[i].get_center())

        seq_group = VGroup(seq_boxes, seq_labels).shift(LEFT*3.5 + UP*1)

        # Rebuild Linked List on Right
        ln1 = VGroup(Rectangle(width=0.6, height=0.6), MathTex("A").scale(0.8))
        ln1[1].move_to(ln1[0].get_center())
        ln2 = VGroup(Rectangle(width=0.6, height=0.6), MathTex("C").scale(0.8))
        ln2[1].move_to(ln2[0].get_center())
        link_nodes = VGroup(ln1, ln2).arrange(RIGHT, buff=1.5).shift(RIGHT*3.5 + UP*1)
        link_arrow = Arrow(ln1.get_right(), ln2.get_left(), buff=0.1)
        link_group = VGroup(link_nodes, link_arrow)

        self.play(Create(seq_group), Create(link_group), run_time=4)
        self.wait(1)

        # Insert 'X' into Sequential List
        x_label_seq = MathTex("X").set_color(RED).next_to(seq_boxes[1], UP, buff=0.5)
        self.play(FadeIn(x_label_seq), run_time=1)
        self.play(
            seq_labels[2].animate.move_to(seq_boxes[3].get_center()),
            seq_labels[1].animate.move_to(seq_boxes[2].get_center()),
            run_time=3
        )
        self.play(x_label_seq.animate.move_to(seq_boxes[1].get_center()), run_time=2)
        self.wait(1)

        # Insert 'X' into Linked List
        ln_new = VGroup(Rectangle(width=0.6, height=0.6), MathTex("X").scale(0.8).set_color(RED))
        ln_new[1].move_to(ln_new[0].get_center())
        ln_new.move_to(link_nodes.get_center() + DOWN*1.5)
        self.play(FadeIn(ln_new), run_time=1)

        arr1 = Arrow(ln1.get_bottom(), ln_new.get_left(), buff=0.1)
        arr2 = Arrow(ln_new.get_right(), ln2.get_bottom(), buff=0.1)

        self.play(Transform(link_arrow, VGroup(arr1, arr2)), run_time=2)
        self.wait(1)

        self.wait(1)
        self.clear()

    def scene7_complexity(self):
        table = MobjectTable(
            [[MathTex("O(1)"), MathTex("O(n)")],
             [MathTex("O(n)"), MathTex("O(1)")]],
            row_labels=[Tex("Access"), Tex("Insert")],
            col_labels=[Tex("Sequential List"), Tex("Linked List")],
            include_outer_lines=True
        ).scale(0.7)

        self.play(Create(table), run_time=3)
        self.wait(1)

        box1 = SurroundingRectangle(table.get_rows()[1], color=YELLOW)
        self.play(Create(box1), run_time=2)
        self.wait(1)

        box2 = SurroundingRectangle(table.get_rows()[2], color=GREEN)
        self.play(Create(box2), run_time=2)
        self.wait(1)

        self.wait(1)
        self.clear()

    def scene8_conclusion(self):
        linear_text = MathTex("(a_1, a_2, \\dots, a_n)").shift(UP*2)
        self.play(Write(linear_text), run_time=2)
        self.wait(1)

        t_n1 = MathTex("a_1").move_to(UP*1)
        t_n2 = MathTex("a_2").move_to(DOWN*0.5 + LEFT*1.5)
        t_n3 = MathTex("a_3").move_to(DOWN*0.5 + RIGHT*1.5)
        t_nd = MathTex("\\dots").move_to(DOWN*2 + LEFT*1.5)
        t_nn = MathTex("a_n").move_to(DOWN*2 + RIGHT*1.5)

        lines = VGroup(
            Line(t_n1.get_bottom(), t_n2.get_top()),
            Line(t_n1.get_bottom(), t_n3.get_top()),
            Line(t_n2.get_bottom(), t_nd.get_top()),
            Line(t_n3.get_bottom(), t_nn.get_top())
        )

        tree_group = VGroup(t_n1, t_n2, t_n3, t_nd, t_nn, lines)

        self.play(ReplacementTransform(linear_text, tree_group), run_time=4)
        self.wait(2)

        self.wait(1)
        self.clear()