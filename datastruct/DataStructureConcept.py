from manim import *

cn_template = TexTemplate(tex_compiler="xelatex", output_format=".pdf")
cn_template.add_to_preamble(r"\usepackage{ctex}")

class DataStructureConcept(Scene):

    def construct(self):
        self.segment_0_to_8()
        self.segment_8_to_18()
        self.segment_18_to_30()
        self.segment_30_to_42()
        self.segment_42_to_54()
        self.segment_54_to_66()
        self.segment_66_to_78()
        self.segment_78_to_88()


    def create_data_block(self, text, color=BLUE, scale=1.0):

        sq = Square(side_length=0.8, color=color, fill_opacity=0.8)

        txt = Text(str(text), font_size=36, color=WHITE)
        return VGroup(sq, txt).scale(scale)

    def clear_screen(self):

        if self.mobjects:
            self.play(*[FadeOut(m) for m in self.mobjects], run_time=1.0)

    def create_memory_grid(self, rows=4, cols=4, scale=1.0):

        grid = VGroup()
        for r in range(rows):
            for c in range(cols):
                cell = Square(side_length=0.8, stroke_color=GRAY, fill_color=DARK_GRAY, fill_opacity=0.5)
                cell.move_to(RIGHT * (c - cols/2 + 0.5) * 0.8 + UP * (rows/2 - r - 0.5) * 0.8)
                grid.add(cell)
        return grid.scale(scale)


    def segment_0_to_8(self):
        # 预设5个初始位置，缓速飞入
        start_positions = [
            [-3.5, 1.5, 0], [2.5, 2.0, 0], [-1.5, -2.0, 0], [3.5, -1.5, 0], [0, 0, 0]
        ]
        blocks = VGroup(*[self.create_data_block(i+1) for i in range(5)])
        for b, pos in zip(blocks, start_positions):
            b.move_to(pos)

        # 缓速飞入
        self.play(FadeIn(blocks, shift=UP), run_time=2.5)
        self.wait(0.5)

        # 2. 变数组形态
        arr_target = VGroup(*[self.create_data_block(i+1) for i in range(5)]).arrange(RIGHT, buff=0.2)
        self.play(Transform(blocks, arr_target), run_time=1.5)
        self.wait(0.5)

        # 3. 链表展示
        ll_arrows = VGroup()
        for i in range(4):
            arr = Arrow(blocks[i].get_right(), blocks[i+1].get_left(), buff=0.1, color=WHITE)
            ll_arrows.add(arr)
        self.play(Create(ll_arrows), run_time=1.0)
        self.wait(1.0)

        # 4. 树状展示
        tree_pos = [UP*1.5, LEFT*1.5, RIGHT*1.5, LEFT*2.5+DOWN*1.5, LEFT*0.5+DOWN*1.5]
        tree_target = VGroup(*[self.create_data_block(i+1).move_to(tree_pos[i]) for i in range(5)])

        self.play(Transform(blocks, tree_target), FadeOut(ll_arrows), run_time=1.5)

        # 树的连接箭头
        tree_arrows = VGroup(
            Arrow(blocks[0].get_bottom(), blocks[1].get_top(), buff=0.1, color=WHITE),
            Arrow(blocks[0].get_bottom(), blocks[2].get_top(), buff=0.1, color=WHITE),
            Arrow(blocks[1].get_bottom(), blocks[3].get_top(), buff=0.1, color=WHITE),
            Arrow(blocks[1].get_bottom(), blocks[4].get_top(), buff=0.1, color=WHITE),
        )
        self.play(Create(tree_arrows), run_time=1.0)
        self.wait(1.0)

        # 5. 标题出现
        title = Text("同样的数据，为什么可以有不同的“结构”？", font_size=40, color=WHITE).to_edge(UP)
        self.play(Write(title), run_time=1.0)
        self.wait(1.5)

        # 结束清屏
        self.clear_screen()


    def segment_8_to_18(self):

        split_line = Line(UP*3.5, DOWN*3.5, color=WHITE)
        left_title = Text("逻辑结构", font_size=32, color=WHITE).move_to(UP*3 + LEFT*3.5)
        right_title = Text("物理结构", font_size=32, color=WHITE).move_to(UP*3 + RIGHT*3.5)
        self.play(Create(split_line), Write(left_title), Write(right_title), run_time=1.0)

        # root, L, R, LL, LR
        d_root = Dot(UP*1.5 + LEFT*3.5, color=BLUE).scale(1.5)
        d_l = Dot(UP*0 + LEFT*4.5, color=BLUE).scale(1.5)
        d_r = Dot(UP*0 + LEFT*2.5, color=BLUE).scale(1.5)
        d_ll = Dot(DOWN*1.5 + LEFT*5.2, color=BLUE).scale(1.5)
        d_lr = Dot(DOWN*1.5 + LEFT*3.8, color=BLUE).scale(1.5)
        dots = VGroup(d_root, d_l, d_r, d_ll, d_lr)

        arrows = VGroup(
            Arrow(d_root, d_l, buff=0.1, color=WHITE), Arrow(d_root, d_r, buff=0.1, color=WHITE),
            Arrow(d_l, d_ll, buff=0.1, color=WHITE), Arrow(d_l, d_lr, buff=0.1, color=WHITE)
        )
        left_graph = VGroup(dots, arrows)

        right_grid = self.create_memory_grid(4, 4).move_to(RIGHT*3.5 + DOWN*0.5)
        blocks_fall = VGroup(
            self.create_data_block("A", RED, 0.8).move_to(right_grid[0].get_center()),
            self.create_data_block("B", GREEN, 0.8).move_to(right_grid[5].get_center()),
            self.create_data_block("C", PURPLE, 0.8).move_to(right_grid[10].get_center())
        )

        self.play(Create(left_graph), Create(right_grid), run_time=2.0)
        self.play(FadeIn(blocks_fall, shift=DOWN), run_time=1.0)
        self.wait(1.0)

        # 文字转换
        left_title_new = Text("看关系", font_size=36, color=WHITE).move_to(left_title.get_center())
        right_title_new = Text("看存储", font_size=36, color=WHITE).move_to(right_title.get_center())
        self.play(Transform(left_title, left_title_new), Transform(right_title, right_title_new), run_time=1.0)
        self.wait(1.5)

        self.clear_screen()


    def segment_18_to_30(self):

        # 公式出现并保留在上方
        eq = MathTex(r"\text{逻辑结构} = \text{元素} + \text{关系}", tex_template=cn_template, font_size=48, color=WHITE)
        eq.move_to(UP*2.5)
        self.play(Write(eq), run_time=1.5)

        # 2. 画面下方举例：A -> B -> C
        n_a = Circle(radius=0.4, color=BLUE).move_to(LEFT*3)
        n_b = Circle(radius=0.4, color=BLUE)
        n_c = Circle(radius=0.4, color=BLUE).move_to(RIGHT*3)
        lbls = VGroup(Text("A", color=WHITE).move_to(n_a), Text("B", color=WHITE).move_to(n_b), Text("C", color=WHITE).move_to(n_c))
        arrs = VGroup(Arrow(n_a, n_b, color=WHITE), Arrow(n_b, n_c, color=WHITE))

        example_abc = VGroup(n_a, n_b, n_c, lbls, arrs).move_to(UP*0.5)
        self.play(Create(example_abc), run_time=1.5)
        self.wait(1.5)

        # 3. 演变成数组、树、图简图
        self.play(FadeOut(example_abc), run_time=0.5)

        mini_arr = VGroup(*[Square(side_length=0.4, color=WHITE).shift(RIGHT*0.4*i) for i in range(4)]).move_to(LEFT*4 + DOWN*1.5)
        arr_desc = Text("数组", font_size=20, color=WHITE).next_to(mini_arr, DOWN)

        mini_tree_dots = VGroup(*[Dot(color=WHITE) for _ in range(3)])
        mini_tree_dots[0].move_to(DOWN*1.0); mini_tree_dots[1].move_to(DOWN*2.0+LEFT*0.5); mini_tree_dots[2].move_to(DOWN*2.0+RIGHT*0.5)
        mini_tree_lines = VGroup(Line(mini_tree_dots[0], mini_tree_dots[1], color=WHITE), Line(mini_tree_dots[0], mini_tree_dots[2], color=WHITE))
        mini_tree = VGroup(mini_tree_dots, mini_tree_lines)
        tree_desc = Text("树", font_size=20, color=WHITE).next_to(mini_tree, DOWN)

        mini_graph_dots = VGroup(*[Dot(color=WHITE).move_to(RIGHT*4+DOWN*1.5 + UP*0.6*np.sin(i*2*np.pi/4) + RIGHT*0.6*np.cos(i*2*np.pi/4)) for i in range(4)])
        mini_graph_lines = VGroup(Line(mini_graph_dots[0],mini_graph_dots[1], color=WHITE), Line(mini_graph_dots[1],mini_graph_dots[2], color=WHITE), Line(mini_graph_dots[2],mini_graph_dots[3], color=WHITE), Line(mini_graph_dots[0],mini_graph_dots[2], color=WHITE))
        mini_graph = VGroup(mini_graph_dots, mini_graph_lines)
        graph_desc = Text("图", font_size=20, color=WHITE).next_to(mini_graph, DOWN)

        self.play(
            Create(mini_arr), FadeIn(arr_desc),
            Create(mini_tree), FadeIn(tree_desc),
            Create(mini_graph), FadeIn(graph_desc),
            run_time=2.0
        )
        self.wait(1.5)

        self.clear_screen()


    def segment_30_to_42(self):

        # 数组连续
        grid_arr = self.create_memory_grid(1, 5, scale=0.8).move_to(UP*2 + LEFT*3.5)
        arr_title = Text("数组(连续)", font_size=24, color=WHITE).next_to(grid_arr, UP)

        # 链表分散
        grid_ll = self.create_memory_grid(3, 4, scale=0.8).move_to(UP*1.5 + RIGHT*3.5)
        ll_title = Text("链表(分散)", font_size=24, color=WHITE).next_to(grid_ll, UP)

        # 树分散
        grid_tree = self.create_memory_grid(3, 8, scale=0.8).move_to(DOWN*2)
        tree_title = Text("树(链式存储)", font_size=24, color=WHITE).next_to(grid_tree, UP)

        self.play(FadeIn(grid_arr), FadeIn(arr_title), FadeIn(grid_ll), FadeIn(ll_title), FadeIn(grid_tree), FadeIn(tree_title), run_time=1.5)

        # 填充数组
        arr_blocks = VGroup(*[self.create_data_block(i, BLUE, 0.7).move_to(grid_arr[i]) for i in range(4)])
        self.play(FadeIn(arr_blocks, shift=DOWN), run_time=1.0)

        # 填充链表
        ll_idx = [0, 7, 10]
        ll_blocks = VGroup(*[self.create_data_block(i, GREEN, 0.7).move_to(grid_ll[idx]) for i, idx in enumerate(ll_idx)])
        ll_arrows = VGroup(
            CurvedArrow(ll_blocks[0].get_right(), ll_blocks[1].get_top(), color=WHITE),
            CurvedArrow(ll_blocks[1].get_bottom(), ll_blocks[2].get_top(), angle=TAU/4, color=WHITE)
        )
        self.play(FadeIn(ll_blocks), Create(ll_arrows), run_time=1.5)

        # 填充树
        tree_idx = [3, 9, 13, 20]
        t_blocks = VGroup(*[self.create_data_block(i, PURPLE, 0.7).move_to(grid_tree[idx]) for i, idx in enumerate(tree_idx)])
        t_lines = VGroup(
            Arrow(t_blocks[0], t_blocks[1], buff=0.1, color=WHITE),
            Arrow(t_blocks[0], t_blocks[2], buff=0.1, color=WHITE),
            Arrow(t_blocks[1], t_blocks[3], buff=0.1, color=WHITE)
        )
        self.play(FadeIn(t_blocks), Create(t_lines), run_time=1.5)
        self.wait(1.5)

        self.clear_screen()


    def segment_42_to_54(self):

        # title = Text("同一逻辑，不同实现 (线性表)", font_size=36, color=WHITE).to_edge(UP)
        # self.play(Write(title), run_time=1.0)

        # 数组组：打包文字和方块，居中
        arr_label = Text("数组连续存储", font_size=24, color=WHITE)
        arr_boxes = VGroup(*[Square(side_length=0.8, color=BLUE) for _ in range(6)]).arrange(RIGHT, buff=0)
        arr_full = VGroup(arr_label, arr_boxes).arrange(RIGHT, buff=0.8).move_to(UP*1.0)

        # 链表组：打包文字和圆圈/箭头，居中
        ll_label = Text("链表分散存储", font_size=24, color=WHITE)
        ll_nodes = VGroup(*[Circle(radius=0.4, color=GREEN) for _ in range(5)]).arrange(RIGHT, buff=1.0)
        ll_arrs = VGroup(*[Arrow(ll_nodes[i].get_right(), ll_nodes[i+1].get_left(), buff=0.1, color=WHITE) for i in range(4)])
        ll_group = VGroup(ll_nodes, ll_arrs)
        ll_full = VGroup(ll_label, ll_group).arrange(RIGHT, buff=0.8).move_to(DOWN*2.0)

        self.play(FadeIn(arr_full), FadeIn(ll_full), run_time=1.5)

        # O(1) vs O(n) 访问演示
        arr_ptr = Arrow(UP, DOWN, color=RED).next_to(arr_boxes[3], UP)
        arr_txt = Text("访问 O(1)", font_size=20, color=WHITE).next_to(arr_ptr, UP)

        ll_ptr = Arrow(UP, DOWN, color=RED).next_to(ll_nodes[0], UP)
        ll_txt = Text("访问 O(n)", font_size=20, color=WHITE).next_to(ll_ptr, UP)

        self.play(GrowArrow(arr_ptr), FadeIn(arr_txt), GrowArrow(ll_ptr), FadeIn(ll_txt), run_time=1.0)

        # 链表跳跃
        for i in range(1, 4):
            self.play(ll_ptr.animate.next_to(ll_nodes[i], UP), ll_txt.animate.next_to(ll_nodes[i], UP+UP*1.5), run_time=0.5)
        self.wait(1.0)

        # 插入演示
        self.play(FadeOut(arr_ptr), FadeOut(arr_txt), FadeOut(ll_ptr), FadeOut(ll_txt), run_time=0.5)

        # 数组插入元素移动
        move_group = VGroup(arr_boxes[3], arr_boxes[4], arr_boxes[5])
        insert_box = Square(side_length=0.8, color=YELLOW).move_to(arr_boxes[3].get_center() + UP*1.2)
        arr_ins_txt = Text("插入 O(n)", font_size=20, color=WHITE).next_to(insert_box, UP)

        self.play(move_group.animate.shift(RIGHT*0.8), run_time=1.0)
        self.play(insert_box.animate.move_to(arr_boxes[3].get_center()), FadeIn(arr_ins_txt), run_time=1.0)

        # 链表插入--指针重定向
        ins_node = Circle(radius=0.4, color=YELLOW).move_to(ll_nodes[1].get_center() + RIGHT*0.9 + DOWN*1.2)
        ll_ins_txt = Text("插入 O(1)", font_size=20, color=WHITE).next_to(ins_node, UP)
        new_a1 = Arrow(ll_nodes[1].get_bottom(), ins_node.get_top(), buff=0.1, color=WHITE)
        new_a2 = Arrow(ins_node.get_right(), ll_nodes[2].get_bottom(), buff=0.1, color=WHITE)

        self.play(FadeIn(ins_node), FadeIn(ll_ins_txt), run_time=0.5)
        self.play(FadeOut(ll_arrs[1]), Create(new_a1), Create(new_a2), run_time=1.0)
        self.wait(1.5)

        self.clear_screen()


    def segment_54_to_66(self):

        eq = MathTex(r"\text{逻辑结构} \rightarrow \text{物理结构}", tex_template=cn_template, font_size=48, color=WHITE)
        eq.move_to(UP*2.5)
        self.play(Write(eq), run_time=1.5)

        # 标签
        left_tag = VGroup(Rectangle(width=2, height=1, color=BLUE, fill_opacity=0.2), Text("查找快", font_size=30, color=WHITE)).move_to(LEFT*3.5 + UP*0.5)
        right_tag = VGroup(Rectangle(width=2, height=1, color=GREEN, fill_opacity=0.2), Text("插入快", font_size=30, color=WHITE)).move_to(RIGHT*3.5 + UP*0.5)
        self.play(FadeIn(left_tag), FadeIn(right_tag), run_time=1.0)

        # 阵列
        arr_mini = VGroup(*[Square(side_length=0.6, color=BLUE) for _ in range(5)]).arrange(RIGHT, buff=0).next_to(left_tag, DOWN, buff=1)
        ll_mini = VGroup(*[Circle(radius=0.3, color=GREEN) for _ in range(3)]).arrange(RIGHT, buff=0.8).next_to(right_tag, DOWN, buff=1)
        ll_arrs = VGroup(Arrow(ll_mini[0], ll_mini[1], buff=0, color=WHITE), Arrow(ll_mini[1], ll_mini[2], buff=0, color=WHITE))

        self.play(Create(arr_mini), Create(ll_mini), Create(ll_arrs), run_time=1.5)

        # 动态速度对比
        arr_jump = CurvedArrow(arr_mini[0].get_top(), arr_mini[4].get_top(), angle=-TAU/3, color=WHITE)
        arr_speed = Text("O(1)", font_size=24, color=WHITE).next_to(arr_jump, DOWN)
        self.play(Create(arr_jump), FadeIn(arr_speed), run_time=1.0)

        new_node = Circle(radius=0.3, color=YELLOW).move_to(ll_mini[1].get_center() + DOWN*1)
        ll_speed = Text("O(1)", font_size=24, color=WHITE).next_to(new_node, DOWN)
        na1 = Arrow(ll_mini[0], new_node, buff=0, color=WHITE)
        na2 = Arrow(new_node, ll_mini[1], buff=0, color=WHITE)

        self.play(FadeOut(ll_arrs[0]), run_time=0.5)
        self.play(FadeIn(new_node), Create(na1), Create(na2), FadeIn(ll_speed), run_time=1.5)
        self.wait(1.5)

        self.clear_screen()


    def segment_66_to_78(self):

        dots = VGroup(Dot(LEFT*4+UP*1.5, color=WHITE), Dot(LEFT*3+UP*0, color=WHITE), Dot(LEFT*5+DOWN*1.5, color=WHITE))
        edges = VGroup(Line(dots[0], dots[1], color=WHITE), Line(dots[1], dots[2], color=WHITE))
        left_graph = VGroup(dots, edges)

        right_grid = self.create_memory_grid(4, 3).move_to(RIGHT*4)
        mem_blocks = VGroup(
            self.create_data_block("X", RED, 0.7).move_to(right_grid[2].get_center()),
            self.create_data_block("Y", GREEN, 0.7).move_to(right_grid[5].get_center()),
            self.create_data_block("Z", BLUE, 0.7).move_to(right_grid[10].get_center())
        )

        center_line = Line(UP*3.5, DOWN*3.5, color=WHITE, stroke_width=2)

        self.play(Create(left_graph), Create(right_grid), FadeIn(mem_blocks), run_time=2.0)
        self.play(Create(center_line), run_time=1.0)

        # 逐层连线
        l1 = Line(dots[0], mem_blocks[0], color=YELLOW, stroke_width=4, stroke_opacity=0.8)
        self.play(Indicate(dots[0]), Indicate(mem_blocks[0]), center_line.animate.set_color(YELLOW).set_stroke(width=6), Create(l1), run_time=1.5)

        l2 = Line(dots[1], mem_blocks[1], color=YELLOW, stroke_width=4, stroke_opacity=0.8)
        self.play(Indicate(dots[1]), Indicate(mem_blocks[1]), Create(l2), run_time=1.5)

        l3 = Line(dots[2], mem_blocks[2], color=YELLOW, stroke_width=4, stroke_opacity=0.8)
        self.play(Indicate(dots[2]), Indicate(mem_blocks[2]), Create(l3), run_time=1.5)
        self.wait(1.5)

        self.clear_screen()


    def segment_78_to_88(self):

        card = RoundedRectangle(width=10, height=3, corner_radius=0.5, color=WHITE, fill_color=BLACK, fill_opacity=0.8)

        # 拆分公式以便单独高亮
        t_ds = MathTex(r"\text{数据结构}", tex_template=cn_template, font_size=60, color=WHITE)
        t_eq = MathTex("=", font_size=60, color=WHITE)
        t_logic = MathTex(r"\text{逻辑}", tex_template=cn_template, font_size=60, color=WHITE)
        t_plus1 = MathTex("+", font_size=60, color=WHITE)
        t_phys = MathTex(r"\text{物理}", tex_template=cn_template, font_size=60, color=WHITE)
        t_plus2 = MathTex("+", font_size=60, color=WHITE)
        t_op = MathTex(r"\text{操作}", tex_template=cn_template, font_size=60, color=WHITE)

        formula = VGroup(t_ds, t_eq, t_logic, t_plus1, t_phys, t_plus2, t_op).arrange(RIGHT, buff=0.4)

        self.play(FadeIn(card), Write(formula), run_time=2.0)
        self.wait(1.0)

        self.play(t_logic.animate.set_color(BLUE).scale(1.3), run_time=1.0)
        self.wait(0.5)


        self.play(t_phys.animate.set_color(GREEN).scale(1.3), run_time=1.0)
        self.wait(0.5)

        self.play(t_op.animate.set_color(YELLOW).scale(1.3), run_time=1.0)
        self.wait(2.0)

        self.clear_screen()