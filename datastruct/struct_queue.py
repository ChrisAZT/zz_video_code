from manim import *

class DataStructureAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0B0B0F"

        self.intro_scene()
        self.define_scene()
        self.stack_scene()
        self.stack_use_scene()
        self.queue_scene()
        self.queue_use_scene()
        self.compare_scene()
        self.ending_scene()

    # --- Layout & Design Helpers ---

    def create_data_block(self, label, is_stack=True):
        color = "#0A84FF" if is_stack else "#30D158"
        rect = RoundedRectangle(
            corner_radius=0.15, width=1.5, height=0.8,
            stroke_width=1.5, stroke_color=color,
            fill_color=color, fill_opacity=0.15
        )
        text = Text(label, font_size=28, color=WHITE)
        return VGroup(rect, text)

    def create_stack(self, items):
        blocks = VGroup(*[self.create_data_block(item, is_stack=True) for item in items])
        blocks.arrange(DOWN, buff=0.1)
        return blocks

    def create_queue(self, items):
        blocks = VGroup(*[self.create_data_block(item, is_stack=False) for item in items])
        blocks.arrange(RIGHT, buff=0.1)
        return blocks

    def safe_center(self, mobject):
        mobject.move_to(ORIGIN)
        if mobject.height > 6.5:
            mobject.scale_to_fit_height(6.5)
        if mobject.width > 12:
            mobject.scale_to_fit_width(11)
        return mobject

    def clear_scene(self):
        if self.mobjects:
            self.play(*[FadeOut(mob) for mob in self.mobjects], run_time=0.8, rate_func=smooth)

    # --- Scene Implementations ---

    def intro_scene(self):
        formula = Text("Order decides efficiency", font_size=40, color=WHITE)
        self.play(FadeIn(formula, shift=UP*0.5), run_time=1.0, rate_func=smooth)
        self.wait(1.0)

        stack_text = Text("Stack", font_size=48, color="#0A84FF")
        queue_text = Text("Queue", font_size=48, color="#30D158")
        texts = VGroup(stack_text, queue_text).arrange(RIGHT, buff=4)
        self.safe_center(texts)

        line = Line(UP*3, DOWN*3, color=WHITE, stroke_width=2)
        glow = Line(UP*3, DOWN*3, color=WHITE, stroke_width=8).set_opacity(0.2)
        glowing_line = VGroup(glow, line)

        self.play(
            ReplacementTransform(formula, texts),
            FadeIn(glowing_line, scale=0.5),
            run_time=1.0, rate_func=smooth
        )
        self.wait(1.5)
        self.clear_scene()

    def define_scene(self):
        stack = self.create_stack(["Top", "Mid", "Bot"])
        stack_label = Text("栈 → 后进先出（LIFO）", font_size=24, color="#0A84FF")
        stack_group = VGroup(stack, stack_label).arrange(DOWN, buff=0.6)

        queue = self.create_queue(["Front", "Mid", "Rear"])
        queue_label = Text("队列 → 先进先出（FIFO）", font_size=24, color="#30D158")
        queue_group = VGroup(queue, queue_label).arrange(DOWN, buff=0.6)

        content = VGroup(stack_group, queue_group).arrange(RIGHT, buff=2.5)
        self.safe_center(content)

        self.play(FadeIn(stack_group, shift=UP*0.5), run_time=0.8, rate_func=smooth)
        self.wait(0.5)
        self.play(FadeIn(queue_group, shift=UP*0.5), run_time=0.8, rate_func=smooth)
        self.wait(1.5)
        self.clear_scene()

    def stack_scene(self):
        stack = self.create_stack(["A", "B", "C"])
        stack.move_to(DOWN * 1)

        top_pointer = Text("top", font_size=24, color="#FF453A")
        arrow = Arrow(start=RIGHT, end=LEFT, color="#FF453A", buff=0.1, max_tip_length_to_length_ratio=0.2)
        pointer_group = VGroup(top_pointer, arrow).arrange(RIGHT, buff=0.1)
        pointer_group.next_to(stack[0], RIGHT, buff=0.3)

        self.play(
            FadeIn(stack, shift=UP*0.5),
            FadeIn(pointer_group, shift=LEFT*0.5),
            run_time=0.8, rate_func=smooth
        )
        self.wait(0.8)

        block_d = self.create_data_block("D", is_stack=True)
        block_d.next_to(stack[0], UP, buff=2)

        push_text = Text("Push(D)", font_size=32, color=WHITE).to_corner(UL)
        self.play(FadeIn(push_text), FadeIn(block_d, shift=DOWN*0.5), run_time=0.8, rate_func=smooth)
        self.wait(0.5)

        target_y = stack[0].get_top()[1] + 0.05 + block_d.height / 2
        self.play(
            block_d.animate(rate_func=smooth).move_to([block_d.get_x(), target_y, 0]),
            pointer_group.animate(rate_func=smooth).shift(UP * (block_d.height + 0.1)),
            run_time=0.8
        )

        self.play(
            stack.animate(rate_func=there_and_back).scale(0.95, about_edge=DOWN),
            block_d.animate(rate_func=there_and_back).shift(DOWN * 0.05),
            run_time=0.6
        )
        stack.add_to_back(block_d)
        self.wait(1.0)

        pop_text = Text("Pop()", font_size=32, color=WHITE).to_corner(UL)
        self.play(ReplacementTransform(push_text, pop_text), run_time=0.6, rate_func=smooth)

        self.play(
            block_d.animate(rate_func=smooth).shift(UP * 1.5),
            pointer_group.animate(rate_func=smooth).shift(DOWN * (block_d.height + 0.1)),
            run_time=0.8
        )
        self.play(FadeOut(block_d, shift=UP*0.5), run_time=0.6, rate_func=smooth)

        formula = Text("LIFO = Last In First Out", font_size=36, color="#0A84FF").to_edge(DOWN, buff=1)
        self.play(FadeIn(formula, shift=UP*0.5), run_time=0.8, rate_func=smooth)
        self.wait(1.5)
        self.clear_scene()

    def stack_use_scene(self):
        title = Text("栈应用 (Stack Applications)", font_size=36, color=WHITE).to_edge(UP, buff=1)
        self.play(FadeIn(title, shift=DOWN*0.5), run_time=0.8, rate_func=smooth)

        apps = ["撤销操作", "浏览器返回", "函数调用栈"]
        app_texts = VGroup(*[Text(app, font_size=28, color="#0A84FF") for app in apps]).arrange(DOWN, buff=0.8)
        app_texts.move_to(LEFT * 3)

        for i, text in enumerate(app_texts):
            self.play(FadeIn(text, shift=RIGHT*0.5), run_time=0.6, rate_func=smooth)
            if i < 2:
                self.wait(0.6)

        self.wait(0.5)

        calls = ["main()", "A()", "B()"]
        blocks = []
        for i, call in enumerate(calls):
            b = self.create_data_block(call, is_stack=True)
            if i == 0:
                b.move_to(RIGHT * 3 + DOWN * 1.5)
            else:
                b.next_to(blocks[-1], UP, buff=0.1)
            blocks.append(b)

        for b in blocks:
            self.play(FadeIn(b, shift=DOWN*0.5), run_time=0.6, rate_func=smooth)
        self.wait(1.0)

        for b in reversed(blocks):
            self.play(b.animate(rate_func=smooth).shift(UP * 1), run_time=0.5)
            self.play(FadeOut(b), run_time=0.3, rate_func=smooth)

        self.wait(1.0)
        self.clear_scene()

    def queue_scene(self):
        queue = self.create_queue(["A", "B", "C"])
        queue.move_to(ORIGIN)

        front_text = Text("front", font_size=24, color="#FF453A")
        rear_text = Text("rear", font_size=24, color="#FF453A")

        front_arrow = Arrow(start=DOWN, end=UP, color="#FF453A", buff=0.1, max_tip_length_to_length_ratio=0.2)
        rear_arrow = Arrow(start=DOWN, end=UP, color="#FF453A", buff=0.1, max_tip_length_to_length_ratio=0.2)

        front_group = VGroup(front_text, front_arrow).arrange(DOWN, buff=0.1).next_to(queue[0], DOWN, buff=0.2)
        rear_group = VGroup(rear_text, rear_arrow).arrange(DOWN, buff=0.1).next_to(queue[2], DOWN, buff=0.2)

        self.play(FadeIn(queue, shift=LEFT*0.5), run_time=0.8, rate_func=smooth)
        self.play(
            FadeIn(front_group, shift=UP*0.3),
            FadeIn(rear_group, shift=UP*0.3),
            run_time=0.6, rate_func=smooth
        )
        self.wait(0.8)

        enq_text = Text("Enqueue(D)", font_size=32, color=WHITE).to_corner(UL)
        self.play(FadeIn(enq_text), run_time=0.6, rate_func=smooth)

        block_d = self.create_data_block("D", is_stack=False)
        block_d.next_to(queue[2], RIGHT, buff=2)
        self.play(FadeIn(block_d, shift=LEFT*0.5), run_time=0.6, rate_func=smooth)
        self.wait(0.5)

        target_x = queue[2].get_right()[0] + 0.05 + block_d.width / 2
        self.play(
            block_d.animate(rate_func=smooth).move_to([target_x, queue[2].get_y(), 0]),
            run_time=0.8
        )
        self.play(
            rear_group.animate(rate_func=smooth).next_to(block_d, DOWN, buff=0.2),
            run_time=0.6
        )
        queue.add(block_d)
        self.wait(1.0)

        deq_text = Text("Dequeue()", font_size=32, color=WHITE).to_corner(UL)
        self.play(ReplacementTransform(enq_text, deq_text), run_time=0.6, rate_func=smooth)

        block_a = queue[0]
        self.play(
            block_a.animate(rate_func=smooth).shift(LEFT * 1.5),
            front_group.animate(rate_func=smooth).next_to(queue[1], DOWN, buff=0.2),
            run_time=0.8
        )
        self.play(FadeOut(block_a, shift=LEFT*0.5), run_time=0.6, rate_func=smooth)

        formula = Text("FIFO = First In First Out", font_size=36, color="#30D158").to_edge(DOWN, buff=1)
        self.play(FadeIn(formula, shift=UP*0.5), run_time=0.8, rate_func=smooth)
        self.wait(1.5)
        self.clear_scene()

    def queue_use_scene(self):
        title = Text("队列应用 (Queue Applications)", font_size=36, color=WHITE).to_edge(UP, buff=1)
        self.play(FadeIn(title, shift=DOWN*0.5), run_time=0.8, rate_func=smooth)

        apps = ["打印任务队列", "任务调度", "消息队列"]
        for app in apps:
            app_text = Text(app, font_size=28, color="#30D158").move_to(UP * 1)
            self.play(FadeIn(app_text, shift=DOWN*0.3), run_time=0.6, rate_func=smooth)

            tasks = VGroup(*[self.create_data_block(f"T{i+1}", is_stack=False) for i in range(3)])
            tasks.arrange(RIGHT, buff=0.2).move_to(DOWN * 1)

            for t in tasks:
                t.shift(RIGHT * 6)
                self.play(t.animate(rate_func=smooth).shift(LEFT * 6), run_time=0.5)

            self.wait(0.5)

            for t in tasks:
                self.play(
                    t.animate(rate_func=smooth).shift(LEFT * 2),
                    FadeOut(t, run_time=0.4),
                    run_time=0.5
                )

            self.play(FadeOut(app_text), run_time=0.5, rate_func=smooth)

        self.wait(0.5)
        self.clear_scene()

    def compare_scene(self):
        stack_title = Text("栈 (Stack)", font_size=36, color="#0A84FF").to_edge(UP).shift(LEFT * 4)
        queue_title = Text("队列 (Queue)", font_size=36, color="#30D158").to_edge(UP).shift(RIGHT * 4)

        self.play(
            FadeIn(stack_title, shift=RIGHT*0.5),
            FadeIn(queue_title, shift=LEFT*0.5),
            run_time=0.8, rate_func=smooth
        )

        categories = ["规则", "操作", "应用"]
        stack_attrs = ["后进先出 (LIFO)", "Push / Pop", "撤销操作"]
        queue_attrs = ["先进先出 (FIFO)", "入队 / 出队", "任务调度"]

        for i in range(3):
            y_pos = UP * (1.2 - i * 1.5)
            cat = Text(categories[i], font_size=28, color=WHITE).move_to(y_pos)
            s_attr = Text(stack_attrs[i], font_size=24, color="#0A84FF").move_to(y_pos + LEFT * 4)
            q_attr = Text(queue_attrs[i], font_size=24, color="#30D158").move_to(y_pos + RIGHT * 4)

            self.play(FadeIn(cat, shift=UP*0.3), run_time=0.6, rate_func=smooth)
            self.play(
                FadeIn(s_attr, shift=RIGHT*0.3),
                FadeIn(q_attr, shift=LEFT*0.3),
                run_time=0.8, rate_func=smooth
            )
            self.wait(0.8)

        self.wait(1.5)
        self.clear_scene()

    def ending_scene(self):
        text1 = Text("Data Structures Shape Logic", font_size=42, color=WHITE)
        self.safe_center(text1)
        self.play(FadeIn(text1, scale=0.9), run_time=1.0, rate_func=smooth)
        self.wait(1.2)

        text2 = Text("Stack & Queue", font_size=56)
        text2[0:5].set_color("#0A84FF")
        text2[5].set_color(WHITE)
        text2[6:].set_color("#30D158")

        self.safe_center(text2)
        self.play(ReplacementTransform(text1, text2), run_time=1.0, rate_func=smooth)
        self.wait(2.0)
        self.clear_scene()