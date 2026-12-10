"""Tema 1 — Gravedad y Mecánica Cuántica (Escenas 1, 2A-3D, 2B-2D y 3)."""
from __future__ import annotations

import numpy as np
from manim import *

from style import (
    AMBER_QM,
    BG_DARK,
    BLUE_GR,
    CORAL_ERR,
    CYAN_SOFT,
    GOLD_QM,
    GRID_MUTED,
    LAVENDER_UV,
    MINT_EFT,
    PHYSICS_TEX_TEMPLATE,
    TEXT_MAIN,
    TEXT_MUTED,
    SyncMixin,
    apply_global_style,
    make_glow_dot,
    make_light_cone,
    make_status_badge,
    make_units_badge,
)

apply_global_style()


class Escena1_Choque(Scene, SyncMixin):
    """Escena 1: El choque de dos arquitecturas (RG dinámica vs. MC sobre fondo fijo)."""

    def construct(self):
        self.setup_timings("Escena1_Choque")
        self.wait(0.35)

        # --- s1_01: Dos pilares ---
        d1 = self.seg_dur("s1_01", 8.5)
        divider = DashedLine(UP * 2.9, DOWN * 2.6, color=GRID_MUTED, stroke_width=1.8, dash_length=0.14)
        left_title = Text("Relatividad General", font="Helvetica Neue", font_size=26, weight=BOLD, color=BLUE_GR)
        left_title.move_to(LEFT * 3.45 + UP * 3.15)
        right_title = Text("Mecánica Cuántica", font="Helvetica Neue", font_size=26, weight=BOLD, color=GOLD_QM)
        right_title.move_to(RIGHT * 3.45 + UP * 3.15)

        self.play(Create(divider), FadeIn(left_title, shift=DOWN * 0.2), FadeIn(right_title, shift=DOWN * 0.2), run_time=1.8)
        self.wait_rest(d1, 1.8)

        # --- s1_02: Relatividad General (malla deformable + ecuación de Einstein) ---
        d2 = self.seg_dur("s1_02", 13.0)
        eq_gr = MathTex(
            r"G_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=34,
            color=BLUE_GR,
        ).move_to(LEFT * 3.45 + UP * 2.35)

        plane_gr = NumberPlane(
            x_range=[-2.6, 2.6, 0.65],
            y_range=[-2.0, 2.0, 0.65],
            x_length=5.4,
            y_length=4.0,
            background_line_style={"stroke_color": BLUE_GR, "stroke_width": 1.3, "stroke_opacity": 0.45},
            axis_config={"stroke_color": BLUE_GR, "stroke_width": 1.6, "stroke_opacity": 0.55},
        ).move_to(LEFT * 3.45 + DOWN * 0.45)

        center_gr = plane_gr.get_center()
        mass_gr = make_glow_dot(center_gr, color=CYAN_SOFT, radius=0.16, halo_radius=0.52, halo_opacity=0.28)

        def warp_gr(pt):
            rel = pt - center_gr
            r = np.linalg.norm(rel[:2])
            pull = 0.52 / (r * r + 0.55)
            return pt - np.array([rel[0] * pull, rel[1] * pull, 0.0])

        self.play(Write(eq_gr), Create(plane_gr), run_time=2.2)
        plane_gr.prepare_for_nonlinear_transform()
        self.play(
            FadeIn(mass_gr, scale=0.4),
            plane_gr.animate.apply_function(warp_gr),
            run_time=2.8,
            rate_func=smooth,
        )
        self.wait_rest(d2, 5.0)

        # --- s1_03: Mecánica Cuántica (fondo rígido + superposición coherente) ---
        d3 = self.seg_dur("s1_03", 12.5)
        eq_qm = MathTex(
            r"i\hbar \frac{\partial}{\partial t}|\psi\rangle = \hat{H}|\psi\rangle",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=34,
            color=GOLD_QM,
        ).move_to(RIGHT * 3.45 + UP * 2.35)

        plane_qm = NumberPlane(
            x_range=[-2.6, 2.6, 0.65],
            y_range=[-2.0, 2.0, 0.65],
            x_length=5.4,
            y_length=4.0,
            background_line_style={"stroke_color": GRID_MUTED, "stroke_width": 1.1, "stroke_opacity": 0.4},
            axis_config={"stroke_color": TEXT_MUTED, "stroke_width": 1.4, "stroke_opacity": 0.5},
        ).move_to(RIGHT * 3.45 + DOWN * 0.45)

        qm_center = plane_qm.get_center()
        phase_t = ValueTracker(0.0)

        def wave_packet():
            t = phase_t.get_value()
            xs = np.linspace(-2.3, 2.3, 180)
            pts = []
            for x in xs:
                env1 = np.exp(-((x + 0.95) ** 2) / 0.28)
                env2 = np.exp(-((x - 0.95) ** 2) / 0.28)
                y = 0.85 * (env1 + env2) * np.cos(6.5 * x - 4.0 * t)
                pts.append(qm_center + np.array([x, y, 0.0]))
            curve = VMobject(stroke_color=GOLD_QM, stroke_width=2.8)
            curve.set_points_smoothly(pts)
            return curve

        wave_mob = always_redraw(wave_packet)
        ket_label = MathTex(
            r"|\psi\rangle = \frac{1}{\sqrt{2}}\left(|x_1\rangle + |x_2\rangle\right)",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=26,
            color=GOLD_QM,
        ).move_to(RIGHT * 3.45 + DOWN * 2.15)

        self.play(Write(eq_qm), Create(plane_qm), run_time=2.0)
        self.play(Create(wave_mob), FadeIn(ket_label, shift=UP * 0.15), run_time=1.8)
        self.play(phase_t.animate.set_value(2.4), run_time=3.2, rate_func=linear)
        self.wait_rest(d3, 7.0)

        # --- s1_04: Colisión — masa en superposición -> dos geometrías + conos basculando ---
        d4 = self.seg_dur("s1_04", 16.0)
        wave_mob.clear_updaters()
        self.play(
            FadeOut(VGroup(divider, left_title, right_title, eq_gr, eq_qm, plane_gr, mass_gr, plane_qm, wave_mob, ket_label)),
            run_time=1.2,
        )

        # Dos mallas fantasma (azul y lavanda) deformadas hacia x1 y x2
        p_left = LEFT * 2.5 + DOWN * 0.25
        p_right = RIGHT * 2.5 + DOWN * 0.25

        def make_warped_mesh(focus_pt, color, opacity):
            mesh = NumberPlane(
                x_range=[-5.6, 5.6, 0.8],
                y_range=[-2.3, 2.3, 0.8],
                x_length=11.2,
                y_length=4.6,
                background_line_style={"stroke_color": color, "stroke_width": 1.2, "stroke_opacity": opacity},
                axis_config={"stroke_color": color, "stroke_width": 1.2, "stroke_opacity": opacity},
            ).move_to(DOWN * 0.25)
            mesh.prepare_for_nonlinear_transform()

            def fn(pt):
                rel = pt - focus_pt
                r2 = rel[0] ** 2 + rel[1] ** 2
                pull = 0.72 / (r2 + 0.75)
                return pt - np.array([rel[0] * pull, rel[1] * pull, 0.0])

            mesh.apply_function(fn)
            return mesh

        mesh_a = make_warped_mesh(p_left, BLUE_GR, 0.30)
        mesh_b = make_warped_mesh(p_right, LAVENDER_UV, 0.28)

        mass_1 = make_glow_dot(p_left, color=GOLD_QM, radius=0.18, halo_radius=0.58, halo_opacity=0.25)
        mass_2 = make_glow_dot(p_right, color=GOLD_QM, radius=0.18, halo_radius=0.58, halo_opacity=0.25)
        lbl_1 = MathTex(r"|x_1\rangle", tex_template=PHYSICS_TEX_TEMPLATE, font_size=26, color=GOLD_QM).next_to(mass_1, DOWN, buff=0.2)
        lbl_1.add_background_rectangle(color=BG_DARK, opacity=0.72, buff=0.07)
        lbl_2 = MathTex(r"|x_2\rangle", tex_template=PHYSICS_TEX_TEMPLATE, font_size=26, color=GOLD_QM).next_to(mass_2, DOWN, buff=0.2)
        lbl_2.add_background_rectangle(color=BG_DARK, opacity=0.72, buff=0.07)

        tilt_tr = ValueTracker(0.0)
        cone_positions = [DOWN * 0.9, ORIGIN, UP * 0.9]

        def dynamic_cones():
            ang = 0.36 * np.sin(tilt_tr.get_value())
            grp = VGroup()
            for pos in cone_positions:
                c1 = make_light_cone(pos + DOWN * 0.25, tilt_angle=ang, size=0.52, color=BLUE_GR, opacity=0.22)
                c2 = make_light_cone(pos + DOWN * 0.25, tilt_angle=-ang, size=0.52, color=LAVENDER_UV, opacity=0.20)
                grp.add(c1, c2)
            return grp

        cones_mob = always_redraw(dynamic_cones)
        q_mark = MathTex(
            r"|g^{(1)}_{\mu\nu}\rangle + |g^{(2)}_{\mu\nu}\rangle \; =\; ?",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=36,
            color=CORAL_ERR,
        ).move_to(UP * 2.55)

        self.play(
            FadeIn(mesh_a),
            FadeIn(mesh_b),
            FadeIn(VGroup(mass_1, mass_2, lbl_1, lbl_2)),
            FadeIn(cones_mob),
            Write(q_mark),
            run_time=2.2,
        )
        self.play(tilt_tr.animate.set_value(2.5 * TAU), run_time=6.8, rate_func=linear)
        cones_mob.clear_updaters()

        # Título de apertura sobre la malla azul atenuada
        title = Text("Gravedad y Mecánica Cuántica", font="Helvetica Neue", font_size=46, weight=BOLD, color=TEXT_MAIN)
        subtitle = Text(
            "De la teoría efectiva a la estructura del espacio-tiempo",
            font="Helvetica Neue",
            font_size=24,
            color=BLUE_GR,
        ).next_to(title, DOWN, buff=0.32)
        title_box = VGroup(title, subtitle).move_to(UP * 0.15)

        self.play(
            FadeOut(VGroup(mesh_b, mass_1, mass_2, lbl_1, lbl_2, cones_mob, q_mark)),
            mesh_a.animate.set_opacity(0.14),
            FadeIn(title_box, shift=UP * 0.2),
            run_time=2.0,
        )
        self.wait_rest(d4, 12.2, pad=1.0)
        self.play(FadeOut(VGroup(title_box, mesh_a)), run_time=0.8)


class Escena2A_QFTCurvo3D(ThreeDScene, SyncMixin):
    """Escena 2A (3D): QFT en espacio-tiempo curvo fijo + ecuación de Klein-Gordon covariante."""

    def construct(self):
        self.setup_timings("Escena2A_QFTCurvo3D")
        self.set_camera_orientation(phi=64 * DEGREES, theta=-48 * DEGREES, zoom=0.92)
        self.wait(0.35)

        # HUD fijo en cámara
        badge = make_status_badge("RESULTADO ESTABLECIDO", MINT_EFT)
        units = make_units_badge(r"\hbar = c = 1,\; (-,+,+,+)")
        self.add_fixed_in_frame_mobjects(badge, units)

        # --- s2a_01: Superficie curva fija + campo escalar cuántico oscilando ---
        d1 = self.seg_dur("s2a_01", 15.0)

        def z_surf(u, v):
            return 0.42 * np.sin(0.95 * u) * np.cos(0.95 * v) - 0.18 * np.exp(-0.25 * (u**2 + v**2))

        surface = Surface(
            lambda u, v: np.array([u, v, z_surf(u, v)]),
            u_range=[-2.8, 2.8],
            v_range=[-2.8, 2.8],
            resolution=(26, 26),
            fill_color=BLUE_GR,
            fill_opacity=0.26,
            stroke_color=BLUE_GR,
            stroke_width=0.75,
            checkerboard_colors=False,
        )

        phase = ValueTracker(0.0)
        v_lines = np.linspace(-2.0, 2.0, 5)

        def quantum_field_waves():
            t = phase.get_value()
            grp = VGroup()
            for v0 in v_lines:
                curve = ParametricFunction(
                    lambda u, vv=v0: np.array(
                        [
                            u,
                            vv,
                            z_surf(u, vv) + 0.30 * np.cos(1.5 * u - 2.0 * t) * np.cos(0.8 * vv + 0.4 * t),
                        ]
                    ),
                    t_range=[-2.4, 2.4, 0.16],
                    color=GOLD_QM,
                    stroke_width=2.6,
                )
                grp.add(curve)
            return grp

        field_mob = always_redraw(quantum_field_waves)

        self.play(FadeIn(badge), FadeIn(units), Create(surface), run_time=2.4)
        self.begin_ambient_camera_rotation(rate=0.11)
        self.play(FadeIn(field_mob), run_time=1.2)
        self.play(phase.animate.set_value(3.2), run_time=max(2.0, d1 - 3.6), rate_func=linear)
        self.wait(0.45)

        # --- s2a_02: Ecuación de Klein-Gordon covariante (HUD fijo arriba) ---
        d2 = self.seg_dur("s2a_02", 9.0)
        eq_kg = MathTex(
            r"\left(\Box_g - m^2 - \xi R\right)\hat{\phi} = 0",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=38,
            color=TEXT_MAIN,
        ).move_to(UP * 2.55)
        eq_kg.set_color_by_tex(r"\Box_g", BLUE_GR)
        eq_kg.set_color_by_tex(r"\hat{\phi}", GOLD_QM)
        eq_bg = RoundedRectangle(
            corner_radius=0.16,
            width=eq_kg.width + 0.65,
            height=eq_kg.height + 0.38,
            stroke_color=BLUE_GR,
            stroke_width=1.3,
            fill_color=BG_DARK,
            fill_opacity=0.84,
        ).move_to(eq_kg.get_center())
        eq_hud = VGroup(eq_bg, eq_kg)
        self.add_fixed_in_frame_mobjects(eq_hud)

        self.play(FadeIn(eq_bg), Write(eq_kg), phase.animate.set_value(5.0), run_time=2.6, rate_func=linear)
        rem = max(1.0, d2 - 2.6 + 0.8)
        self.play(phase.animate.set_value(5.0 + rem * 0.7), run_time=rem, rate_func=linear)
        self.stop_ambient_camera_rotation()
        field_mob.clear_updaters()
        self.play(FadeOut(VGroup(surface, field_mob, eq_hud, badge, units)), run_time=0.7)


class Escena2B_Bogoliubov(Scene, SyncMixin):
    """Escena 2B (2D): Modos en Minkowski vs. espacio curvo y transformación de Bogoliubov."""

    def construct(self):
        self.setup_timings("Escena2B_Bogoliubov")
        self.wait(0.35)

        badge = make_status_badge("RESULTADO ESTABLECIDO", MINT_EFT)
        units = make_units_badge(r"\hbar = c = 1")
        self.add(badge, units)

        # --- s2b_01: Minkowski — separación limpia de frecuencias ---
        d1 = self.seg_dur("s2b_01", 11.5)
        ax_left = Axes(
            x_range=[-3.0, 3.0, 1],
            y_range=[-1.4, 1.4, 1],
            x_length=5.4,
            y_length=2.8,
            axis_config={"color": TEXT_MUTED, "stroke_width": 1.8, "include_tip": True},
        ).move_to(LEFT * 3.1 + UP * 0.65)
        w_pos_lbl = MathTex(r"\omega > 0 \; (u_k)", tex_template=PHYSICS_TEX_TEMPLATE, font_size=24, color=BLUE_GR).next_to(
            ax_left.c2p(1.7, 1.25), UP, buff=0.05
        )
        w_neg_lbl = MathTex(r"\omega < 0 \; (u_k^*)", tex_template=PHYSICS_TEX_TEMPLATE, font_size=24, color=TEXT_MUTED).next_to(
            ax_left.c2p(-1.7, 1.25), UP, buff=0.05
        )
        title_mink = Text("Espacio plano (Minkowski)", font="Helvetica Neue", font_size=22, color=BLUE_GR).next_to(
            ax_left, UP, buff=0.55
        )

        wave_pos = ax_left.plot(lambda x: 0.72 * np.sin(3.2 * x), x_range=[0.1, 2.8], color=BLUE_GR, stroke_width=2.6)
        wave_neg = ax_left.plot(lambda x: 0.72 * np.sin(3.2 * x), x_range=[-2.8, -0.1], color=TEXT_MUTED, stroke_width=2.2)
        vac_box = MathTex(
            r"\hat{a}_k |0\rangle = 0 \quad (\text{vacío único})",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=26,
            color=GOLD_QM,
        ).next_to(ax_left, DOWN, buff=0.35)

        self.play(FadeIn(title_mink), Create(ax_left), FadeIn(w_pos_lbl), FadeIn(w_neg_lbl), run_time=1.8)
        self.play(Create(wave_pos), Create(wave_neg), Write(vac_box), run_time=2.2)
        self.wait_rest(d1, 4.0)

        # --- s2b_02: Espacio curvo — rotación de base de modos (mezcla + y -) ---
        d2 = self.seg_dur("s2b_02", 12.5)
        center_r = RIGHT * 3.25 + UP * 0.65
        title_curv = Text("Espacio curvo (sin Killing temporal)", font="Helvetica Neue", font_size=22, color=CORAL_ERR).move_to(
            RIGHT * 3.25 + UP * 2.55
        )
        title_curv.match_y(title_mink)

        # Plano de base (u_k, u_k^*) y base rotada (\tilde u_j, \tilde u_j^*)
        u_vec = Arrow(center_r + LEFT * 0.2 + DOWN * 0.9, center_r + RIGHT * 2.1 + DOWN * 0.9, buff=0, color=BLUE_GR, stroke_width=3)
        ustar_vec = Arrow(center_r + LEFT * 0.2 + DOWN * 0.9, center_r + LEFT * 0.2 + UP * 1.15, buff=0, color=TEXT_MUTED, stroke_width=3)
        u_lbl = MathTex(r"u_k", tex_template=PHYSICS_TEX_TEMPLATE, font_size=26, color=BLUE_GR).next_to(u_vec, RIGHT, buff=0.1)
        ustar_lbl = MathTex(r"u_k^*", tex_template=PHYSICS_TEX_TEMPLATE, font_size=26, color=TEXT_MUTED).next_to(ustar_vec, UP, buff=0.1)

        origin_r = center_r + LEFT * 0.2 + DOWN * 0.9
        tilde_tip = origin_r + RIGHT * 1.75 + UP * 1.15
        tilde_vec = Arrow(origin_r, tilde_tip, buff=0, color=GOLD_QM, stroke_width=3.2)
        tilde_lbl = MathTex(r"\tilde{u}_j", tex_template=PHYSICS_TEX_TEMPLATE, font_size=28, color=GOLD_QM).next_to(tilde_tip, UR, buff=0.08)

        # Proyecciones alfa y beta
        proj_alpha = DashedLine(tilde_tip, np.array([tilde_tip[0], origin_r[1], 0]), color=BLUE_GR, stroke_width=2.0)
        proj_beta = DashedLine(tilde_tip, np.array([origin_r[0], tilde_tip[1], 0]), color=CORAL_ERR, stroke_width=2.4)
        beta_seg = Line(origin_r, np.array([origin_r[0], tilde_tip[1], 0]), color=CORAL_ERR, stroke_width=4.5)
        beta_tag = MathTex(r"\beta_{jk} \neq 0", tex_template=PHYSICS_TEX_TEMPLATE, font_size=24, color=CORAL_ERR).next_to(
            beta_seg, LEFT, buff=0.12
        )

        self.play(FadeIn(title_curv), GrowArrow(u_vec), GrowArrow(ustar_vec), FadeIn(u_lbl, ustar_lbl), run_time=1.8)
        self.play(GrowArrow(tilde_vec), FadeIn(tilde_lbl), run_time=1.4)
        self.play(Create(proj_alpha), Create(proj_beta), Create(beta_seg), Write(beta_tag), run_time=1.8)
        self.wait_rest(d2, 5.0)

        # --- s2b_03: Ecuación de Bogoliubov y número de partículas en el vacío ---
        d3 = self.seg_dur("s2b_03", 12.5)
        eq_bog = MathTex(
            r"\tilde{u}_j",
            r"=",
            r"\sum_k \Big(",
            r"\alpha_{jk}",
            r"u_k",
            r"+",
            r"\beta_{jk}",
            r"u_k^*",
            r"\Big)",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=34,
            color=TEXT_MAIN,
        ).move_to(DOWN * 1.45 + LEFT * 2.5)
        eq_bog.set_color_by_tex(r"\tilde{u}_j", GOLD_QM)
        eq_bog.set_color_by_tex(r"u_k", BLUE_GR)
        eq_bog.set_color_by_tex(r"\beta_{jk}", CORAL_ERR)

        eq_num = MathTex(
            r"\langle 0 | \tilde{N}_j | 0 \rangle = \sum_k |\beta_{jk}|^2 > 0",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=34,
            color=TEXT_MAIN,
        ).move_to(DOWN * 1.45 + RIGHT * 2.95)
        eq_num.set_color_by_tex(r"\beta", CORAL_ERR)

        arrow_imp = MathTex(r"\Longrightarrow", tex_template=PHYSICS_TEX_TEMPLATE, font_size=34, color=CORAL_ERR).move_to(
            DOWN * 1.45 + RIGHT * 0.25
        )
        lesson = Text(
            "Los campos son fundamentales; las partículas dependen de la geometría.",
            font="Helvetica Neue",
            font_size=22,
            color=GOLD_QM,
        ).move_to(DOWN * 2.42)

        self.play(FadeOut(vac_box), Write(eq_bog), run_time=2.0)
        self.play(Indicate(eq_bog.get_part_by_tex(r"\beta_{jk}"), color=CORAL_ERR, scale_factor=1.3), run_time=1.1)
        self.play(FadeIn(arrow_imp), Write(eq_num), run_time=2.0)
        self.play(FadeIn(lesson, shift=UP * 0.15), run_time=1.4)
        self.wait_rest(d3, 6.5, pad=1.0)
        self.play(FadeOut(Group(*[m for m in self.mobjects if isinstance(m, VMobject)])), run_time=0.7)


class Escena3_Semiclasica(Scene, SyncMixin):
    """Escena 3: Gravedad semiclásica y experimento conceptual tipo Page-Geilker."""

    def construct(self):
        self.setup_timings("Escena3_Semiclasica")
        self.wait(0.35)

        badge = make_status_badge("APROXIMACIÓN DE CAMPO MEDIO", GOLD_QM)
        self.play(FadeIn(badge), run_time=0.7)

        # --- s3_01: Morph Einstein clásica -> Semiclásica ---
        d1 = self.seg_dur("s3_01", 11.5)
        eq_classic = MathTex(
            r"G_{\mu\nu}",
            r"=",
            r"\frac{8\pi G}{c^4}",
            r"T_{\mu\nu}",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=42,
        ).move_to(UP * 2.2)
        eq_classic[0].set_color(BLUE_GR)
        eq_classic[3].set_color(TEXT_MAIN)

        eq_semi = MathTex(
            r"G_{\mu\nu}",
            r"=",
            r"\frac{8\pi G}{c^4}",
            r"\langle \psi | \hat{T}_{\mu\nu} | \psi \rangle_{\text{ren}}",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=42,
        ).move_to(UP * 2.2)
        eq_semi[0].set_color(BLUE_GR)
        eq_semi[3].set_color(GOLD_QM)

        lbl_cl = Text("Geometría clásica", font="Helvetica Neue", font_size=18, color=BLUE_GR).next_to(eq_semi[0], DOWN, buff=0.18)
        lbl_qm = Text("Valor esperado cuántico", font="Helvetica Neue", font_size=18, color=GOLD_QM).next_to(eq_semi[3], DOWN, buff=0.18)

        self.play(Write(eq_classic), run_time=1.8)
        self.play(TransformMatchingTex(eq_classic, eq_semi), run_time=2.0)
        self.play(FadeIn(lbl_cl), FadeIn(lbl_qm), Circumscribe(eq_semi[1], color=CORAL_ERR, fade_out=True), run_time=1.6)
        self.wait_rest(d1, 5.4)

        # --- s3_02: Renormalización en espacio curvo ---
        d2 = self.seg_dur("s3_02", 10.5)
        ren_note = MathTex(
            r"\text{Renormalización en } g_{\mu\nu} \;\Longrightarrow\; \text{contratérminos } R^2,\; R_{\mu\nu}R^{\mu\nu}",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=26,
            color=TEXT_MUTED,
        ).move_to(UP * 1.15)
        self.play(FadeIn(ren_note, shift=UP * 0.15), run_time=1.6)
        self.wait_rest(d2, 1.6)

        # --- s3_03 & s3_04: Experimento Page-Geilker (dos paneles lado a lado, partícula P desplazada) ---
        d3 = self.seg_dur("s3_03", 9.0)
        d4 = self.seg_dur("s3_04", 16.5)

        self.play(FadeOut(ren_note), run_time=0.6)

        # Paneles lado a lado en y in [-2.55, 1.25]
        panel_l_box = RoundedRectangle(
            corner_radius=0.18, width=5.9, height=3.65, stroke_color=CORAL_ERR, stroke_width=1.4, fill_color=CORAL_ERR, fill_opacity=0.05
        ).move_to(LEFT * 3.25 + DOWN * 0.72)
        panel_r_box = RoundedRectangle(
            corner_radius=0.18, width=5.9, height=3.65, stroke_color=MINT_EFT, stroke_width=1.4, fill_color=MINT_EFT, fill_opacity=0.05
        ).move_to(RIGHT * 3.25 + DOWN * 0.72)

        t_left = Text("Predicción semiclásica", font="Helvetica Neue", font_size=19, weight=BOLD, color=CORAL_ERR).move_to(
            panel_l_box.get_top() + DOWN * 0.26
        )
        t_right = Text("Tras medir la posición real", font="Helvetica Neue", font_size=19, weight=BOLD, color=MINT_EFT).move_to(
            panel_r_box.get_top() + DOWN * 0.26
        )

        # Geometría isósceles dentro de cada panel: L y R arriba (con aire bajo título), P desplazada abajo
        c_l = panel_l_box.get_center()
        mL_a = c_l + LEFT * 1.65 + UP * 0.36
        mR_a = c_l + RIGHT * 1.65 + UP * 0.36
        mMid_a = c_l + UP * 0.36
        p_a = c_l + DOWN * 1.22

        sphere_L_a = make_glow_dot(mL_a, color=GOLD_QM, radius=0.21, halo_radius=0.42, halo_opacity=0.20)
        sphere_R_a = make_glow_dot(mR_a, color=GOLD_QM, radius=0.21, halo_radius=0.42, halo_opacity=0.20)
        lbl_La = MathTex(r"\tfrac{1}{2}|L\rangle", tex_template=PHYSICS_TEX_TEMPLATE, font_size=21, color=GOLD_QM).next_to(sphere_L_a, UP, buff=0.08)
        lbl_Ra = MathTex(r"\tfrac{1}{2}|R\rangle", tex_template=PHYSICS_TEX_TEMPLATE, font_size=21, color=GOLD_QM).next_to(sphere_R_a, UP, buff=0.08)
        test_a = make_glow_dot(p_a, color=CYAN_SOFT, radius=0.10, halo_radius=0.24, halo_opacity=0.22)
        lbl_pa = MathTex(r"P", tex_template=PHYSICS_TEX_TEMPLATE, font_size=21, color=CYAN_SOFT).next_to(test_a, DOWN, buff=0.08)

        # Panel derecho: inicialmente misma superposición
        c_r = panel_r_box.get_center()
        mL_b = c_r + LEFT * 1.65 + UP * 0.36
        mR_b = c_r + RIGHT * 1.65 + UP * 0.36
        p_b = c_r + DOWN * 1.22

        sphere_L_b = make_glow_dot(mL_b, color=GOLD_QM, radius=0.21, halo_radius=0.42, halo_opacity=0.20)
        sphere_R_b = make_glow_dot(mR_b, color=GOLD_QM, radius=0.21, halo_radius=0.42, halo_opacity=0.20)
        lbl_Lb = MathTex(r"|L\rangle", tex_template=PHYSICS_TEX_TEMPLATE, font_size=21, color=GOLD_QM).next_to(sphere_L_b, UP, buff=0.10)
        lbl_Rb = MathTex(r"|R\rangle", tex_template=PHYSICS_TEX_TEMPLATE, font_size=21, color=GOLD_QM).next_to(sphere_R_b, UP, buff=0.10)
        test_b = make_glow_dot(p_b, color=CYAN_SOFT, radius=0.10, halo_radius=0.24, halo_opacity=0.22)
        lbl_pb = MathTex(r"P", tex_template=PHYSICS_TEX_TEMPLATE, font_size=21, color=CYAN_SOFT).next_to(test_b, DOWN, buff=0.08)

        self.play(
            Create(panel_l_box),
            FadeIn(t_left),
            FadeIn(VGroup(sphere_L_a, sphere_R_a, lbl_La, lbl_Ra, test_a, lbl_pa)),
            run_time=2.2,
        )
        self.wait_rest(d3, 2.8)

        # s3_04: Fuerza semiclásica hacia el punto medio vacío vs. fuerza real hacia |L>
        empty_mid = DashedVMobject(Circle(radius=0.22, color=CORAL_ERR, stroke_width=2.0).move_to(mMid_a), num_dashes=10)
        f_semi = Arrow(p_a, mMid_a + DOWN * 0.30, buff=0.14, color=CORAL_ERR, stroke_width=4.0)
        f_semi_lbl = MathTex(r"\vec{F}_{\text{prom}}", tex_template=PHYSICS_TEX_TEMPLATE, font_size=24, color=CORAL_ERR).next_to(
            f_semi, RIGHT, buff=0.14
        )
        cross_mark = Cross(empty_mid, stroke_color=CORAL_ERR, stroke_width=3.5).scale(0.95)

        self.play(Create(empty_mid), GrowArrow(f_semi), Write(f_semi_lbl), run_time=2.0)
        self.play(Create(cross_mark), run_time=0.8)

        # Panel derecho: colapso/correlación hacia |L> y fuerza diagonal nítida
        f_real = Arrow(p_b, mL_b + DOWN * 0.22 + RIGHT * 0.20, buff=0.14, color=MINT_EFT, stroke_width=4.2)
        f_real_lbl = MathTex(r"\vec{F}_{\text{real}}", tex_template=PHYSICS_TEX_TEMPLATE, font_size=24, color=MINT_EFT).next_to(
            f_real.get_center(), UR, buff=0.16
        )
        # 6 líneas de campo sutiles hacia |L> evitando 90° (|L>) y 270° (bajo |L>)
        ray_angles = [0, PI / 4, 3 * PI / 4, PI, 5 * PI / 4, 7 * PI / 4]
        field_rays = VGroup(
            *[
                Arrow(
                    mL_b + 0.92 * np.array([np.cos(a), np.sin(a), 0]),
                    mL_b + 0.42 * np.array([np.cos(a), np.sin(a), 0]),
                    buff=0,
                    color=MINT_EFT,
                    stroke_width=1.6,
                    stroke_opacity=0.55,
                    max_tip_length_to_length_ratio=0.25,
                )
                for a in ray_angles
            ]
        )

        self.play(
            Create(panel_r_box),
            FadeIn(t_right),
            FadeIn(VGroup(sphere_L_b, sphere_R_b, lbl_Lb, lbl_Rb, test_b, lbl_pb)),
            run_time=1.8,
        )
        self.play(
            sphere_R_b.animate.set_opacity(0.28),
            lbl_Rb.animate.set_opacity(0.38),
            sphere_L_b.animate.scale(1.15),
            GrowArrow(f_real),
            Write(f_real_lbl),
            FadeIn(field_rays),
            run_time=2.4,
        )
        self.wait_rest(d4, 7.0, pad=1.0)
        self.play(FadeOut(Group(*[m for m in self.mobjects if isinstance(m, VMobject)])), run_time=0.7)
