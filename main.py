from manim import *
import math


class PythagoreanProof(Scene):
    def construct(self):
        scale_factor = 0.8  # scaling
        a_len = 3
        b_len = 4
        
        # colours
        TRIANGLE_COLOR = BLUE_C
        TRIANGLE_OPACITY = 0.8
        C_SQUARE_COLOR = RED_C
        AB_SQUARE_COLOR = GREEN_C

        total_side = a_len + b_len
        frame = Square(side_length=total_side, color=WHITE, stroke_width=2)
        frame.scale(scale_factor)
        
        # State 1
        t1 = Polygon([0, a_len, 0], [0, a_len + b_len, 0], [a_len, a_len+b_len, 0], 
                     color=WHITE, fill_color=TRIANGLE_COLOR, fill_opacity=TRIANGLE_OPACITY)
        # Top-Right Triangle
        t2 = Polygon([a_len, a_len + b_len, 0], [a_len + b_len, b_len, 0], [a_len + b_len, a_len + b_len, 0], 
                     color=WHITE, fill_color=TRIANGLE_COLOR, fill_opacity=TRIANGLE_OPACITY)
        # Bottom-Right Triangle
        t3 = Polygon([b_len, 0, 0], [a_len + b_len, 0, 0], [a_len + b_len, b_len, 0], 
                     color=WHITE, fill_color=TRIANGLE_COLOR, fill_opacity=TRIANGLE_OPACITY)
        # Bottom-Left Triangle
        t4 = Polygon([b_len, 0, 0], [0, 0, 0], [0, a_len, 0], 
                     color=WHITE, fill_color=TRIANGLE_COLOR, fill_opacity=TRIANGLE_OPACITY)
        
        c_square = Polygon([b_len, 0, 0], [a_len+b_len, b_len, 0], [a_len, a_len+b_len, 0], [0, a_len, 0], 
                     color=C_SQUARE_COLOR, fill_opacity=0.5)

        all_t = VGroup(t1, t2, t3, t4, c_square)
        triangles = VGroup(t1, t2, t3, t4)
        
        # Centering
        all_t.move_to(ORIGIN)
        all_t.scale(scale_factor)

        c_text = MathTex("c^2").move_to(c_square.get_center())

        # State 2    
        fr1 = Polygon([b_len, 0, 0], [b_len+a_len, 0, 0], [b_len+a_len, b_len, 0], 
                      color=WHITE, fill_color=TRIANGLE_COLOR, fill_opacity=TRIANGLE_OPACITY)
        fr2 = Polygon([b_len, 0, 0], [b_len+a_len, b_len, 0], [b_len, b_len, 0], 
                      color=WHITE, fill_color=TRIANGLE_COLOR, fill_opacity=TRIANGLE_OPACITY)
        fr3 = Polygon([0, b_len, 0], [b_len, b_len, 0], [0, b_len+a_len, 0], 
                      color=WHITE, fill_color=TRIANGLE_COLOR, fill_opacity=TRIANGLE_OPACITY)
        fr4 = Polygon([b_len, b_len, 0], [b_len, b_len+a_len, 0], [0, b_len+a_len, 0], 
                      color=WHITE, fill_color=TRIANGLE_COLOR, fill_opacity=TRIANGLE_OPACITY)

        final_triangles = VGroup(fr3, fr4, fr2, fr1)
        final_triangles.move_to(ORIGIN)
        final_triangles.scale(scale_factor)
        
        # Final Squaress
        a_square = Square(side_length=a_len * scale_factor, color=AB_SQUARE_COLOR, fill_opacity=0.5)
        a_square.move_to(final_triangles.get_corner(UR) + DL * (a_len * scale_factor / 2)) # Top Right
        
        b_square = Square(side_length=b_len * scale_factor, color=AB_SQUARE_COLOR, fill_opacity=0.5)
        b_square.move_to(final_triangles.get_corner(DL) + UR * (b_len * scale_factor / 2)) # Bottom Left
        
        a_text = MathTex("a^2").move_to(a_square.get_center())
        b_text = MathTex("b^2").move_to(b_square.get_center())

        # Animation
        self.play(FadeIn(frame))
        self.play(DrawBorderThenFill(triangles), run_time=2)
        self.wait(1)

        self.play(FadeIn(c_square), Write(c_text))
        self.wait(1)
        
        equation = MathTex("a^2 + b^2", "=", "c^2")
        equation.to_edge(UP)
        self.play(Write(equation[2]))
        self.wait(1)

        self.play(FadeOut(c_square), FadeOut(c_text))
        
        self.play(
            Transform(t1, fr3),
            Transform(t2, fr4),
            Transform(t3, fr2),
            Transform(t4, fr1),
            run_time=3,
            path_arc=PI/2
        )
        self.wait(1)

        self.play(FadeIn(a_square), Write(a_text))
        self.play(FadeIn(b_square), Write(b_text))
        self.wait(1)
        
        self.play(Write(equation[0]), Write(equation[1]))
        self.wait(1)
        
        # finishing offf
        box = SurroundingRectangle(equation, color=YELLOW)
        self.play(Create(box))
        
        self.wait(3)
