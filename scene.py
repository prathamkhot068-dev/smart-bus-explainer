from manim import *

class SmartBusExplainer(ThreeDScene):
    def construct(self):
        title = Text("Smart Bus Safety Door System", font_size=36, color=YELLOW)
        subtitle = Text("Automated Passenger Counting & Door Control", font_size=20)
        subtitle.next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(1.5)
        self.play(FadeOut(title), FadeOut(subtitle))

        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)

        sensors = Cube(side_length=1.2, fill_color=BLUE, fill_opacity=0.8).shift(LEFT * 3.5)
        mcu = Cube(side_length=1.5, fill_color=GREEN, fill_opacity=0.8)
        door = Prism(dimensions=[0.4, 2.0, 2.2], fill_color=ORANGE, fill_opacity=0.8).shift(RIGHT * 3.5)

        s_label = Text("IR / Entry Sensors", font_size=18).to_corner(UL).shift(DOWN * 0.5)
        m_label = Text("Arduino / ESP32 + 16x2 LCD", font_size=18).to_edge(UP)
        d_label = Text("Auto Door Servo", font_size=18).to_corner(UR).shift(DOWN * 0.5)

        self.add_fixed_in_frame_mobjects(s_label, m_label, d_label)
        self.play(Create(sensors), Create(mcu), Create(door))

        arrow1 = Arrow3D(start=sensors.get_right(), end=mcu.get_left(), color=YELLOW)
        arrow2 = Arrow3D(start=mcu.get_right(), end=door.get_left(), color=RED)
        self.play(Create(arrow1), Create(arrow2))

        self.begin_ambient_camera_rotation(rate=0.25)
        self.wait(3)
        self.stop_ambient_camera_rotation()

        status = Text("Count: 40/40 (FULL) -> Door Closing", font_size=24, color=RED).to_edge(DOWN)
        self.add_fixed_in_frame_mobjects(status)
        self.play(Write(status), door.animate.shift(LEFT * 0.8))
        self.wait(2)
