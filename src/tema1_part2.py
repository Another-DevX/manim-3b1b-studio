"""Tema 1 — Gravedad y Mecánica Cuántica (Escenas 4, 5, 6 y 7)."""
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
    make_status_badge,
    make_units_badge,
    wavy_circle,
    wavy_line,
)

apply_global_style()


class Escena4_Graviton(Scene, SyncMixin):
    """Escena 4 (2 Actos): Cuantización perturbativa, polarizaciones +/x y no-renormalizabilidad."""

    def construct(self):
        self.setup_timings("Escena4_Graviton")
        self.wait(0.35)

        units = make_units_badge(r"\hbar = c = 1")
        self.play(FadeIn(units), run_time=0.6)

        # --- ACTO 1: s4_01 Expansión perturbativa ---
        d1 = self.seg_dur("s4_01", 12.0)
        eq_exp = MathTex(
            r"g_{\mu\nu} = \eta_{\mu\nu} + \kappa \, h_{\mu\nu}, \qquad \kappa = \sqrt{32\pi G}",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=38,
            color=TEXT_MAIN,
        ).move_to(UP * 2.45)
        eq_exp.set_color_by_tex(r"\eta", TEXT_MUTED)
        eq_exp.set_color_by_tex(r"\kappa", GOLD_QM)
        eq_exp.set_color_by_tex(r"h_{\mu\nu}", BLUE_GR)

        self.play(Write(eq_exp), run_time=2.2)
        self.wait_rest(d1, 2.8)

        # --- s4_02: Polarizaciones h_+ y h_x del gravitón (20 puntos luminosos por anillo) ---
        d2 = self.seg_dur("s4_02", 14.5)
        t_tr = ValueTracker(0.0)
        r0 = 1.18
        amp = 0.28
        angles = np.linspace(0, TAU, 20, endpoint=False)
        c_plus = LEFT * 3.15 + DOWN * 0.2
        c_cross = RIGHT * 3.15 + DOWN * 0.2

        # Ejes de referencia punteados
        ref_plus = VGroup(
            DashedLine(c_plus + LEFT * 1.65, c_plus + RIGHT * 1.65, color=GRID_MUTED, stroke_width=1.4),
            DashedLine(c_plus + DOWN * 1.65, c_plus + UP * 1.65, color=GRID_MUTED, stroke_width=1.4),
        )
        ref_cross = VGroup(
            DashedLine(c_cross + np.array([-1.18, -1.18, 0]), c_cross + np.array([1.18, 1.18, 0]), color=GRID_MUTED, stroke_width=1.4),
            DashedLine(c_cross + np.array([-1.18, 1.18, 0]), c_cross + np.array([1.18, -1.18, 0]), color=GRID_MUTED, stroke_width=1.4),
        )

        def ring_plus():
            s = amp * np.cos(t_tr.get_value())
            grp = VGroup()
            for a in angles:
                x0, y0 = r0 * np.cos(a), r0 * np.sin(a)
                pt = c_plus + np.array([x0 * (1 + s), y0 * (1 - s), 0.0])
                grp.add(make_glow_dot(pt, color=BLUE_GR, radius=0.06, halo_radius=0.14, halo_opacity=0.22))
            return grp

        def ring_cross():
            s = amp * np.cos(t_tr.get_value())
            grp = VGroup()
            for a in angles:
                x0, y0 = r0 * np.cos(a), r0 * np.sin(a)
                pt = c_cross + np.array([x0 + s * y0, y0 + s * x0, 0.0])
                grp.add(make_glow_dot(pt, color=CYAN_SOFT, radius=0.06, halo_radius=0.14, halo_opacity=0.22))
            return grp

        mob_plus = always_redraw(ring_plus)
        mob_cross = always_redraw(ring_cross)

        lbl_plus = MathTex(r"h_+ \text{ (polarización más)}", tex_template=PHYSICS_TEX_TEMPLATE, font_size=25, color=BLUE_GR).move_to(
            c_plus + UP * 1.85
        )
        lbl_cross = MathTex(r"h_\times \text{ (polarización cruz)}", tex_template=PHYSICS_TEX_TEMPLATE, font_size=25, color=CYAN_SOFT).move_to(
            c_cross + UP * 1.85
        )
        grav_tag = Text(
            "Gravitón: m = 0, espín s = 2, helicidad ±2",
            font="Helvetica Neue",
            font_size=22,
            weight=BOLD,
            color=GOLD_QM,
        ).move_to(DOWN * 2.15)

        self.play(
            Create(ref_plus),
            Create(ref_cross),
            FadeIn(mob_plus),
            FadeIn(mob_cross),
            FadeIn(lbl_plus),
            FadeIn(lbl_cross),
            FadeIn(grav_tag, shift=UP * 0.15),
            run_time=1.8,
        )
        self.play(t_tr.animate.set_value(3.0 * TAU), run_time=max(4.0, d2 - 1.8), rate_func=linear)
        self.wait(0.45)

        # --- ACTO 2: s4_03 Dimensión de kappa y acoplamiento efectivo E/M_Pl ---
        d3 = self.seg_dur("s4_03", 14.5)
        mob_plus.clear_updaters()
        mob_cross.clear_updaters()

        kappa_pill_eq = MathTex(
            r"[\kappa] = E^{-1} = L \qquad\Longrightarrow\qquad \kappa \sim M_{\text{Pl}}^{-1}, \quad \alpha_{\text{eff}}(E) \sim \left(\frac{E}{M_{\text{Pl}}}\right)^2",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=30,
            color=GOLD_QM,
        ).move_to(UP * 2.35)
        kappa_box = RoundedRectangle(
            corner_radius=0.15,
            width=kappa_pill_eq.width + 0.55,
            height=kappa_pill_eq.height + 0.34,
            stroke_color=GOLD_QM,
            stroke_width=1.4,
            fill_color=GOLD_QM,
            fill_opacity=0.09,
        ).move_to(kappa_pill_eq.get_center())

        self.play(
            FadeOut(VGroup(eq_exp, ref_plus, ref_cross, mob_plus, mob_cross, lbl_plus, lbl_cross, grav_tag)),
            FadeIn(kappa_box),
            Write(kappa_pill_eq),
            run_time=2.2,
        )
        self.wait_rest(d3, 2.2)

        # --- s4_04: 3 Diagramas de Feynman (Árbol, 1-loop, 2-loops) + fila horizontal de contratérminos ---
        d4 = self.seg_dur("s4_04", 16.5)

        def make_tree(center):
            l1 = wavy_line(center + np.array([-1.25, 0.75, 0]), center + np.array([-0.45, 0, 0]), n_waves=3.5, amplitude=0.06, color=BLUE_GR)
            l2 = wavy_line(center + np.array([-1.25, -0.75, 0]), center + np.array([-0.45, 0, 0]), n_waves=3.5, amplitude=0.06, color=BLUE_GR)
            mid = wavy_line(center + np.array([-0.45, 0, 0]), center + np.array([0.45, 0, 0]), n_waves=3.5, amplitude=0.06, color=CYAN_SOFT)
            r1 = wavy_line(center + np.array([0.45, 0, 0]), center + np.array([1.25, 0.75, 0]), n_waves=3.5, amplitude=0.06, color=BLUE_GR)
            r2 = wavy_line(center + np.array([0.45, 0, 0]), center + np.array([1.25, -0.75, 0]), n_waves=3.5, amplitude=0.06, color=BLUE_GR)
            v1 = Dot(center + np.array([-0.45, 0, 0]), radius=0.065, color=GOLD_QM).set_z_index(5)
            v2 = Dot(center + np.array([0.45, 0, 0]), radius=0.065, color=GOLD_QM).set_z_index(5)
            lbl = MathTex(r"\text{Árbol: } \sim \kappa^2 E^2", tex_template=PHYSICS_TEX_TEMPLATE, font_size=23, color=TEXT_MAIN).move_to(
                center + DOWN * 1.1
            )
            return VGroup(l1, l2, mid, r1, r2, v1, v2, lbl)

        def make_1loop(center):
            l1 = wavy_line(center + np.array([-1.35, 0.75, 0]), center + np.array([-0.48, 0, 0]), n_waves=3.5, amplitude=0.06, color=BLUE_GR)
            l2 = wavy_line(center + np.array([-1.35, -0.75, 0]), center + np.array([-0.48, 0, 0]), n_waves=3.5, amplitude=0.06, color=BLUE_GR)
            loop = wavy_circle(center, radius=0.48, n_waves=10, amplitude=0.05, color=CORAL_ERR)
            r1 = wavy_line(center + np.array([0.48, 0, 0]), center + np.array([1.35, 0.75, 0]), n_waves=3.5, amplitude=0.06, color=BLUE_GR)
            r2 = wavy_line(center + np.array([0.48, 0, 0]), center + np.array([1.35, -0.75, 0]), n_waves=3.5, amplitude=0.06, color=BLUE_GR)
            v1 = Dot(center + np.array([-0.48, 0, 0]), radius=0.065, color=GOLD_QM).set_z_index(5)
            v2 = Dot(center + np.array([0.48, 0, 0]), radius=0.065, color=GOLD_QM).set_z_index(5)
            lbl = MathTex(r"1\text{-loop: } \sim \kappa^2 E^2 (\kappa\Lambda)^2", tex_template=PHYSICS_TEX_TEMPLATE, font_size=23, color=CORAL_ERR).move_to(
                center + DOWN * 1.1
            )
            return VGroup(l1, l2, loop, r1, r2, v1, v2, lbl), loop

        def make_2loop(center):
            l1 = wavy_line(center + np.array([-1.45, 0.75, 0]), center + np.array([-0.74, 0, 0]), n_waves=3.0, amplitude=0.055, color=BLUE_GR)
            l2 = wavy_line(center + np.array([-1.45, -0.75, 0]), center + np.array([-0.74, 0, 0]), n_waves=3.0, amplitude=0.055, color=BLUE_GR)
            loop1 = wavy_circle(center + LEFT * 0.37, radius=0.37, n_waves=8, amplitude=0.045, color=CORAL_ERR)
            loop2 = wavy_circle(center + RIGHT * 0.37, radius=0.37, n_waves=8, amplitude=0.045, color=CORAL_ERR)
            r1 = wavy_line(center + np.array([0.74, 0, 0]), center + np.array([1.45, 0.75, 0]), n_waves=3.0, amplitude=0.055, color=BLUE_GR)
            r2 = wavy_line(center + np.array([0.74, 0, 0]), center + np.array([1.45, -0.75, 0]), n_waves=3.0, amplitude=0.055, color=BLUE_GR)
            v1 = Dot(center + np.array([-0.74, 0, 0]), radius=0.065, color=GOLD_QM).set_z_index(5)
            vm = Dot(center, radius=0.065, color=GOLD_QM).set_z_index(5)
            v2 = Dot(center + np.array([0.74, 0, 0]), radius=0.065, color=GOLD_QM).set_z_index(5)
            lbl = MathTex(r"2\text{-loops: } \sim \kappa^2 E^2 (\kappa\Lambda)^4", tex_template=PHYSICS_TEX_TEMPLATE, font_size=23, color=CORAL_ERR).move_to(
                center + DOWN * 1.1
            )
            return VGroup(l1, l2, loop1, loop2, r1, r2, v1, vm, v2, lbl), VGroup(loop1, loop2)

        d_tree = make_tree(LEFT * 4.35 + UP * 0.45)
        d_1loop, loop_1_mob = make_1loop(ORIGIN + UP * 0.45)
        d_2loop, loop_2_mob = make_2loop(RIGHT * 4.35 + UP * 0.45)

        ct_math = MathTex(
            r"\Delta \mathcal{L} \;\sim\; c_1 R^2 \;+\; c_2 R_{\mu\nu}R^{\mu\nu} \;+\; c_3 R^3 \;+\; \cdots \;\longrightarrow\; \infty",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=29,
            color=CORAL_ERR,
        )
        ct_txt = Text("parámetros libres", font="Helvetica Neue", font_size=22, color=CORAL_ERR)
        counterterms = VGroup(ct_math, ct_txt).arrange(RIGHT, buff=0.18).move_to(DOWN * 1.60)
        verdict = Text(
            "Perturbativamente no renormalizable",
            font="Helvetica Neue",
            font_size=23,
            weight=BOLD,
            color=CORAL_ERR,
        ).move_to(DOWN * 2.42)

        self.play(Create(d_tree), run_time=1.8)
        self.play(Create(d_1loop), run_time=1.8)
        self.play(Create(d_2loop), run_time=1.8)
        self.play(
            ShowPassingFlash(loop_1_mob.copy().set_color(GOLD_QM), time_width=0.5),
            ShowPassingFlash(loop_2_mob.copy().set_color(GOLD_QM), time_width=0.5),
            Write(counterterms),
            run_time=2.4,
        )
        self.play(FadeIn(verdict, shift=UP * 0.15), run_time=1.1)
        self.wait_rest(d4, 8.9, pad=1.0)
        self.play(FadeOut(Group(*[m for m in self.mobjects if isinstance(m, VMobject)])), run_time=0.7)


class Escena5_EFT(Scene, SyncMixin):
    """Escena 5: Gravedad como Teoría Efectiva de Campos (EFT) y potencial de Donoghue."""

    def construct(self):
        self.setup_timings("Escena5_EFT")
        self.wait(0.35)

        badge = make_status_badge("RESULTADO ESTABLECIDO (E ≪ Escala de Planck)", MINT_EFT)
        units = make_units_badge(r"\hbar = c = 1")
        self.play(FadeIn(badge), FadeIn(units), run_time=0.7)

        # --- s5_01: Escala logarítmica de energía viva ---
        d1 = self.seg_dur("s5_01", 12.0)

        energy_line = Line(LEFT * 5.2, RIGHT * 5.2, color=TEXT_MUTED, stroke_width=3.0).move_to(UP * 1.95)
        eft_zone = Rectangle(width=7.8, height=0.38, stroke_width=0, fill_color=MINT_EFT, fill_opacity=0.22).move_to(
            LEFT * 1.3 + UP * 1.95
        )
        uv_zone = Rectangle(width=2.6, height=0.38, stroke_width=0, fill_color=LAVENDER_UV, fill_opacity=0.24).move_to(
            RIGHT * 3.9 + UP * 1.95
        )
        wall = Line(UP * 0.45, DOWN * 0.45, color=CORAL_ERR, stroke_width=4.0).move_to(RIGHT * 2.6 + UP * 1.95)

        lbl_eft = Text("Régimen EFT predictivo", font="Helvetica Neue", font_size=18, color=MINT_EFT).next_to(eft_zone, UP, buff=0.12)
        lbl_uv = Text("Física UV", font="Helvetica Neue", font_size=18, color=LAVENDER_UV).next_to(uv_zone, UP, buff=0.12)
        lbl_mpl = MathTex(r"M_{\text{Pl}} \approx 1.22 \times 10^{19}\text{ GeV}", tex_template=PHYSICS_TEX_TEMPLATE, font_size=22, color=CORAL_ERR).next_to(
            wall, DOWN, buff=0.12
        )

        # Deslizador de energía E en [0, 1] (0 = bajas energías, 1 = cerca de M_Pl)
        e_tr = ValueTracker(0.18)

        def slider_mob():
            x = -5.0 + 7.45 * e_tr.get_value()
            dot = make_glow_dot(np.array([x, 1.95, 0]), color=GOLD_QM, radius=0.10, halo_radius=0.24, halo_opacity=0.30)
            tag = MathTex(r"E", tex_template=PHYSICS_TEX_TEMPLATE, font_size=22, color=GOLD_QM).next_to(dot, DOWN, buff=0.10)
            return VGroup(dot, tag)

        slider = always_redraw(slider_mob)

        self.play(Create(energy_line), FadeIn(eft_zone), FadeIn(uv_zone), Create(wall), FadeIn(lbl_eft, lbl_uv, lbl_mpl), FadeIn(slider), run_time=2.2)
        self.wait_rest(d1, 2.9)

        # --- s5_02: Acción efectiva con opacidad acoplada al deslizador de energía ---
        d2 = self.seg_dur("s5_02", 11.5)
        t_head = MathTex(r"S_{\text{eff}} = \int d^4x\sqrt{-g}\;\Bigg[", tex_template=PHYSICS_TEX_TEMPLATE, font_size=33, color=TEXT_MAIN)
        t_eh = MathTex(r"\frac{M_{\text{Pl}}^2}{16\pi} R", tex_template=PHYSICS_TEX_TEMPLATE, font_size=33, color=MINT_EFT)
        t_r2 = MathTex(r"+\; c_1 R^2 + c_2 R_{\mu\nu}R^{\mu\nu}", tex_template=PHYSICS_TEX_TEMPLATE, font_size=33, color=CORAL_ERR)
        t_r3 = MathTex(r"+\; \mathcal{O}\!\left(\frac{R^3}{M_{\text{Pl}}^2}\right)", tex_template=PHYSICS_TEX_TEMPLATE, font_size=33, color=LAVENDER_UV)
        t_end = MathTex(r"\Bigg]", tex_template=PHYSICS_TEX_TEMPLATE, font_size=33, color=TEXT_MAIN)

        s_eff = VGroup(t_head, t_eh, t_r2, t_r3, t_end).arrange(RIGHT, buff=0.14).move_to(DOWN * 0.15)
        if s_eff.width > 12.2:
            s_eff.scale(12.2 / s_eff.width)

        # Opacidad dinámica de los términos superiores acoplada a e_tr (siempre legibles >= 0.40)
        t_r2.add_updater(lambda m: m.set_opacity(0.45 + 0.55 * (e_tr.get_value() ** 1.4)))
        t_r3.add_updater(lambda m: m.set_opacity(0.38 + 0.62 * (e_tr.get_value() ** 2.0)))

        supp_note = MathTex(
            r"\text{Supresión UV: } \left(\frac{E}{M_{\text{Pl}}}\right)^{2n} \ll 1",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=28,
            color=MINT_EFT,
        ).move_to(DOWN * 1.65)

        self.play(Write(s_eff), run_time=2.2)
        # Subir energía hacia M_Pl (se encienden términos UV) y volver a bajas energías (se atenúan)
        self.play(e_tr.animate.set_value(0.92), run_time=2.6, rate_func=smooth)
        self.play(e_tr.animate.set_value(0.14), FadeIn(supp_note, shift=UP * 0.15), run_time=2.8, rate_func=smooth)
        self.wait_rest(d2, 7.6)

        # --- s5_03: Bucles sin masa -> términos no analíticos ---
        d3 = self.seg_dur("s5_03", 9.0)
        non_analytic = MathTex(
            r"\text{Loops de gravitones sin masa} \;\Longrightarrow\; \ln(-q^2/\mu^2),\;\; \frac{1}{\sqrt{-q^2}} \;\;(\text{universales})",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=26,
            color=CYAN_SOFT,
        ).move_to(DOWN * 1.65)
        self.play(ReplacementTransform(supp_note, non_analytic), run_time=1.8)
        self.wait_rest(d3, 1.8)

        # --- s5_04: Potencial cuántico universal de Donoghue (unidades explícitas con hbar, c) ---
        d4 = self.seg_dur("s5_04", 18.0)
        t_r2.clear_updaters()
        t_r3.clear_updaters()
        slider.clear_updaters()

        units_si = make_units_badge(r"\text{Unidades explícitas } (G, \hbar, c)")

        v_head = MathTex(r"V(r) = -\frac{G m_1 m_2}{r} \Bigg(", tex_template=PHYSICS_TEX_TEMPLATE, font_size=36, color=TEXT_MAIN)
        v_1 = MathTex(r"1", tex_template=PHYSICS_TEX_TEMPLATE, font_size=36, color=BLUE_GR)
        v_p1 = MathTex(r"+", tex_template=PHYSICS_TEX_TEMPLATE, font_size=36, color=TEXT_MAIN)
        v_pn = MathTex(r"3\frac{G(m_1+m_2)}{r c^2}", tex_template=PHYSICS_TEX_TEMPLATE, font_size=36, color=GOLD_QM)
        v_p2 = MathTex(r"+", tex_template=PHYSICS_TEX_TEMPLATE, font_size=36, color=TEXT_MAIN)
        v_q = MathTex(r"\frac{41}{10\pi}\frac{G\hbar}{r^2 c^3}", tex_template=PHYSICS_TEX_TEMPLATE, font_size=36, color=MINT_EFT)
        v_end = MathTex(r"\Bigg)", tex_template=PHYSICS_TEX_TEMPLATE, font_size=36, color=TEXT_MAIN)

        v_eq = VGroup(v_head, v_1, v_p1, v_pn, v_p2, v_q, v_end).arrange(RIGHT, buff=0.22).move_to(UP * 0.15)
        if v_eq.width > 12.2:
            v_eq.scale(12.2 / v_eq.width)

        b1 = Arrow(v_1.get_bottom() + DOWN * 0.58, v_1.get_bottom() + DOWN * 0.12, buff=0, color=BLUE_GR, stroke_width=2.4, max_tip_length_to_length_ratio=0.28)
        b1_t = Text("Newton", font="Helvetica Neue", font_size=18, color=BLUE_GR).next_to(b1, DOWN, buff=0.10)

        b2 = Brace(v_pn, DOWN, color=GOLD_QM, buff=0.15)
        b2_t = Text("RG clásica (1PN)", font="Helvetica Neue", font_size=17, color=GOLD_QM).next_to(b2, DOWN, buff=0.12).shift(LEFT * 0.12)

        b3 = Brace(v_q, DOWN, color=MINT_EFT, buff=0.15)
        b3_t = VGroup(
            Text("Corrección cuántica", font="Helvetica Neue", font_size=17, weight=BOLD, color=MINT_EFT),
            MathTex(r"\propto \ell_{\text{Pl}}^2 / r^2 \;\; (\text{1-loop})", tex_template=PHYSICS_TEX_TEMPLATE, font_size=20, color=MINT_EFT),
        ).arrange(DOWN, buff=0.05).next_to(b3, DOWN, buff=0.10).shift(RIGHT * 0.18)

        self.play(
            FadeOut(VGroup(s_eff, non_analytic)),
            ReplacementTransform(units, units_si),
            Write(v_eq),
            run_time=2.4,
        )
        self.play(
            LaggedStart(
                FadeIn(VGroup(b1, b1_t), shift=UP * 0.1),
                FadeIn(VGroup(b2, b2_t), shift=UP * 0.1),
                FadeIn(VGroup(b3, b3_t), shift=UP * 0.1),
                lag_ratio=0.45,
            ),
            run_time=3.2,
        )
        self.play(Circumscribe(v_q, color=MINT_EFT, buff=0.12, run_time=1.8))
        self.wait_rest(d4, 7.4, pad=1.0)
        self.play(FadeOut(Group(*[m for m in self.mobjects if isinstance(m, VMobject)])), run_time=0.7)


class Escena6_MapaUV(Scene, SyncMixin):
    """Escena 6: Mapa 2x2 con Spotlight de propuestas UV de gravedad cuántica."""

    def construct(self):
        self.setup_timings("Escena6_MapaUV")
        self.wait(0.35)

        badge = make_status_badge("PROPUESTAS EN INVESTIGACIÓN (ESPECULATIVO)", LAVENDER_UV)
        self.play(FadeIn(badge), run_time=0.7)

        # Geometría estricta 2x2 en x in [-6.2, 6.2], y in [-2.70, 2.70]
        card_w, card_h = 5.9, 2.52
        pos_tl = np.array([-3.12, 1.38, 0.0])
        pos_tr = np.array([3.12, 1.38, 0.0])
        pos_bl = np.array([-3.12, -1.42, 0.0])
        pos_br = np.array([3.12, -1.42, 0.0])

        def make_card(pos, title_str, accent, tags_str):
            box = RoundedRectangle(
                corner_radius=0.18,
                width=card_w,
                height=card_h,
                stroke_color=accent,
                stroke_width=1.8,
                fill_color=accent,
                fill_opacity=0.07,
            ).move_to(pos)
            title = Text(title_str, font="Helvetica Neue", font_size=21, weight=BOLD, color=accent).move_to(
                box.get_top() + DOWN * 0.28 + LEFT * 0.0
            )
            tags = Text(tags_str, font="Helvetica Neue", font_size=16, color=TEXT_MUTED).move_to(
                box.get_bottom() + UP * 0.24
            )
            return VGroup(box, title, tags)

        card_str = make_card(pos_tl, "Teoría de Cuerdas", GOLD_QM, "Objetos extendidos  ·  Suavizado UV  ·  Holografía")
        card_lqg = make_card(pos_tr, "Gravedad Cuántica de Bucles", BLUE_GR, "Independencia de fondo  ·  Geometría discreta")
        card_as = make_card(pos_bl, "Seguridad Asintótica", MINT_EFT, "Punto fijo UV  ·  Renormalización no perturbativa")
        card_em = make_card(pos_br, "Gravedad Emergente", LAVENDER_UV, "Holografía  ·  Termodinámica  ·  Entrelazamiento")

        def card_state_anims(card: VGroup, active: bool):
            box, title, tags = card[0], card[1], card[2]
            return [
                box.animate.set_fill(opacity=0.11 if active else 0.03).set_stroke(opacity=1.0 if active else 0.30, width=2.4 if active else 1.3),
                title.animate.set_opacity(1.0 if active else 0.35),
                tags.animate.set_opacity(0.95 if active else 0.28),
            ]

        # --- s6_01: Aparecen las 4 tarjetas tenues ---
        d1 = self.seg_dur("s6_01", 12.0)
        all_cards = VGroup(card_str, card_lqg, card_as, card_em)
        self.play(LaggedStart(*[FadeIn(c, scale=0.96) for c in all_cards], lag_ratio=0.18), run_time=2.0)
        self.play(*[a for c in all_cards for a in card_state_anims(c, False)], run_time=0.8)
        self.wait_rest(d1, 3.5)

        # --- s6_02: Spotlight 1 — Teoría de Cuerdas (vértice puntual -> worldsheet tubular) ---
        d2 = self.seg_dur("s6_02", 14.5)
        c1 = pos_tl + DOWN * 0.02
        pt_v = VGroup(
            Line(c1 + LEFT * 1.8 + UP * 0.52, c1, color=CORAL_ERR, stroke_width=2.6),
            Line(c1 + LEFT * 1.8 + DOWN * 0.52, c1, color=CORAL_ERR, stroke_width=2.6),
            Line(c1, c1 + RIGHT * 1.8 + UP * 0.52, color=CORAL_ERR, stroke_width=2.6),
            Line(c1, c1 + RIGHT * 1.8 + DOWN * 0.52, color=CORAL_ERR, stroke_width=2.6),
            make_glow_dot(c1, color=CORAL_ERR, radius=0.09, halo_radius=0.25, halo_opacity=0.35),
        )
        # Tubo suave (hoja de mundo 2D)
        top_arc = CubicBezier(c1 + LEFT * 1.8 + UP * 0.58, c1 + LEFT * 0.5 + UP * 0.16, c1 + RIGHT * 0.5 + UP * 0.16, c1 + RIGHT * 1.8 + UP * 0.58, color=GOLD_QM, stroke_width=2.6)
        bot_arc = CubicBezier(c1 + LEFT * 1.8 + DOWN * 0.58, c1 + LEFT * 0.5 + DOWN * 0.16, c1 + RIGHT * 0.5 + DOWN * 0.16, c1 + RIGHT * 1.8 + DOWN * 0.58, color=GOLD_QM, stroke_width=2.6)
        ell_l = Ellipse(width=0.22, height=1.16, color=GOLD_QM, stroke_width=1.8).move_to(c1 + LEFT * 1.8)
        ell_m = Ellipse(width=0.16, height=0.52, color=AMBER_QM, stroke_width=1.6).move_to(c1)
        ell_r = Ellipse(width=0.22, height=1.16, color=GOLD_QM, stroke_width=1.8).move_to(c1 + RIGHT * 1.8)
        worldsheet = VGroup(top_arc, bot_arc, ell_l, ell_m, ell_r)

        self.play(*card_state_anims(card_str, True), Create(pt_v), run_time=1.5)
        self.wait(1.0)
        self.play(ReplacementTransform(pt_v, worldsheet), run_time=2.2)
        self.wait_rest(d2, 4.7)

        # --- s6_03: Spotlight 2 — LQG (Red de espín + plano de área + fórmula exacta) ---
        d3 = self.seg_dur("s6_03", 13.0)
        c2 = pos_tr + LEFT * 1.35 + DOWN * 0.04
        n_pts = [
            c2 + LEFT * 1.10 + UP * 0.48,
            c2 + LEFT * 0.10 + UP * 0.55,
            c2 + RIGHT * 0.90 + UP * 0.38,
            c2 + LEFT * 0.90 + DOWN * 0.48,
            c2 + RIGHT * 0.12 + DOWN * 0.52,
            c2 + RIGHT * 1.05 + DOWN * 0.38,
        ]
        edges_idx = [(0, 1), (1, 2), (0, 3), (1, 4), (2, 5), (3, 4), (4, 5), (1, 3)]
        edges = VGroup(*[Line(n_pts[i], n_pts[j], color=BLUE_GR, stroke_width=2.2) for i, j in edges_idx])
        nodes = VGroup(*[Dot(p, radius=0.06, color=CYAN_SOFT) for p in n_pts])
        j_lbls = VGroup(
            MathTex(r"j_1", tex_template=PHYSICS_TEX_TEMPLATE, font_size=18, color=GOLD_QM).move_to((n_pts[0] + n_pts[3]) / 2 + LEFT * 0.24 + UP * 0.24),
            MathTex(r"j_2", tex_template=PHYSICS_TEX_TEMPLATE, font_size=18, color=GOLD_QM).move_to((n_pts[1] + n_pts[4]) / 2 + RIGHT * 0.22 + UP * 0.24),
            MathTex(r"j_3", tex_template=PHYSICS_TEX_TEMPLATE, font_size=18, color=GOLD_QM).move_to((n_pts[2] + n_pts[5]) / 2 + RIGHT * 0.22 + UP * 0.24),
        )
        cut_plane = Line(c2 + LEFT * 1.30 + DOWN * 0.05, c2 + RIGHT * 1.25 + DOWN * 0.05, color=CORAL_ERR, stroke_width=2.4)
        area_eq = MathTex(
            r"A = 8\pi\gamma \ell_{\text{Pl}}^2 \sum_i \sqrt{j_i(j_i+1)}",
            tex_template=PHYSICS_TEX_TEMPLATE,
            font_size=20,
            color=TEXT_MAIN,
        ).move_to(pos_tr + RIGHT * 1.42 + DOWN * 0.04)
        lqg_art = VGroup(edges, nodes, j_lbls, cut_plane, area_eq)

        self.play(
            *card_state_anims(card_str, False),
            worldsheet.animate.set_stroke(opacity=0.35),
            *card_state_anims(card_lqg, True),
            Create(edges),
            FadeIn(nodes, j_lbls),
            run_time=1.8,
        )
        self.play(Create(cut_plane), Write(area_eq), run_time=1.8)
        self.wait_rest(d3, 3.6)

        # --- s6_04: Spotlight 3 — Seguridad Asintótica (flujo RG en espiral al punto fijo) ---
        d4 = self.seg_dur("s6_04", 10.5)
        c3 = pos_bl + DOWN * 0.08
        rg_ax = VGroup(
            Arrow(c3 + LEFT * 1.95 + DOWN * 0.62, c3 + RIGHT * 1.95 + DOWN * 0.62, buff=0, color=TEXT_MUTED, stroke_width=1.6, max_tip_length_to_length_ratio=0.06),
            Arrow(c3 + LEFT * 1.95 + DOWN * 0.62, c3 + LEFT * 1.95 + UP * 0.60, buff=0, color=TEXT_MUTED, stroke_width=1.6, max_tip_length_to_length_ratio=0.14),
            MathTex(r"g", tex_template=PHYSICS_TEX_TEMPLATE, font_size=19, color=TEXT_MUTED).move_to(c3 + RIGHT * 2.12 + DOWN * 0.62),
            MathTex(r"\lambda", tex_template=PHYSICS_TEX_TEMPLATE, font_size=19, color=TEXT_MUTED).move_to(c3 + LEFT * 2.22 + UP * 0.48),
        )
        fp = c3 + RIGHT * 0.15 + UP * 0.04
        spirals = VGroup()
        for phi0 in np.linspace(0, TAU, 5, endpoint=False):
            curve = ParametricFunction(
                lambda s, p0=phi0: fp + np.array([1.05 * np.exp(-0.60 * s) * np.cos(1.7 * s + p0), 0.54 * np.exp(-0.60 * s) * np.sin(1.7 * s + p0), 0]),
                t_range=[0, 3.2, 0.05],
                color=MINT_EFT,
                stroke_width=1.9,
                fill_opacity=0.0,
            )
            spirals.add(curve)
        fp_dot = make_glow_dot(fp, color=GOLD_QM, radius=0.075, halo_radius=0.22, halo_opacity=0.35).set_z_index(4)
        fp_lbl = MathTex(r"(g^*, \lambda^*)", tex_template=PHYSICS_TEX_TEMPLATE, font_size=20, color=GOLD_QM).move_to(fp + RIGHT * 1.45 + UP * 0.35)
        fp_lbl.add_background_rectangle(color=BG_DARK, opacity=0.7, buff=0.05)
        as_art = VGroup(rg_ax, spirals, fp_dot, fp_lbl)

        self.play(
            *card_state_anims(card_lqg, False),
            lqg_art.animate.set_opacity(0.35),
            *card_state_anims(card_as, True),
            Create(rg_ax),
            LaggedStart(*[Create(s) for s in spirals], lag_ratio=0.15),
            FadeIn(fp_dot, fp_lbl),
            run_time=2.4,
        )
        self.wait_rest(d4, 2.4)

        # --- s6_05: Spotlight 4 — Gravedad Emergente (disco frontera + arcos de entrelazamiento) ---
        d5 = self.seg_dur("s6_05", 12.0)
        c4 = pos_br + LEFT * 1.15 + DOWN * 0.02
        rad = 0.62
        bdy_circle = Circle(radius=rad, color=LAVENDER_UV, stroke_width=2.4).move_to(c4)
        n_bdy = 10
        bdy_pts = [c4 + rad * np.array([np.cos(a), np.sin(a), 0]) for a in np.linspace(0, TAU, n_bdy, endpoint=False)]
        bdy_dots = VGroup(*[Dot(p, radius=0.05, color=GOLD_QM) for p in bdy_pts])
        arcs = VGroup()
        pairs = [(0, 3), (1, 5), (2, 7), (4, 8), (6, 9), (0, 6), (2, 8)]
        for i, j in pairs:
            p1, p2 = bdy_pts[i], bdy_pts[j]
            ctrl = c4 + 0.18 * ((p1 + p2) / 2 - c4)
            arcs.add(CubicBezier(p1, ctrl, ctrl, p2, color=BLUE_GR, stroke_width=1.7, stroke_opacity=0.85))
        em_lbl = Text("Espacio-tiempo\nemergente", font="Helvetica Neue", font_size=18, color=CYAN_SOFT, line_spacing=1.15).next_to(
            bdy_circle, RIGHT, buff=0.45
        )
        em_art = VGroup(bdy_circle, arcs, bdy_dots, em_lbl)

        self.play(
            *card_state_anims(card_as, False),
            spirals.animate.set_stroke(opacity=0.35),
            rg_ax.animate.set_opacity(0.35),
            fp_dot.animate.set_opacity(0.35),
            fp_lbl.animate.set_opacity(0.35),
            *card_state_anims(card_em, True),
            Create(bdy_circle),
            FadeIn(bdy_dots),
            LaggedStart(*[Create(a) for a in arcs], lag_ratio=0.12),
            FadeIn(em_lbl),
            run_time=2.6,
        )
        # Re-iluminar limpiamente todo el mapa al cierre de escena sin llenar los fondos
        self.play(
            *[a for c in all_cards for a in card_state_anims(c, True)],
            worldsheet.animate.set_stroke(opacity=0.9),
            lqg_art.animate.set_opacity(0.9),
            spirals.animate.set_stroke(opacity=0.9),
            rg_ax.animate.set_opacity(0.9),
            fp_dot.animate.set_opacity(0.9),
            fp_lbl.animate.set_opacity(0.9),
            run_time=1.4,
        )
        self.wait_rest(d5, 4.0, pad=1.0)
        self.play(FadeOut(Group(*[m for m in self.mobjects if isinstance(m, VMobject)])), run_time=0.7)


class Escena7_FronteraCierre(Scene, SyncMixin):
    """Escena 7 (3 Beats): Brecha de escalas + 3 problemas conceptuales, BMV y Modos B, mapa de la serie."""

    def construct(self):
        self.setup_timings("Escena7_FronteraCierre")
        self.wait(0.35)

        # --- Beat 1 (s7_01): Brecha de 15 órdenes de magnitud + 3 problemas conceptuales ---
        d1 = self.seg_dur("s7_01", 15.5)
        scale_bar = Line(LEFT * 5.2, RIGHT * 5.2, color=TEXT_MUTED, stroke_width=3.2).move_to(UP * 1.95)
        dot_lhc = make_glow_dot(LEFT * 4.7 + UP * 1.95, color=BLUE_GR, radius=0.10, halo_radius=0.22)
        dot_mpl = make_glow_dot(RIGHT * 4.7 + UP * 1.95, color=LAVENDER_UV, radius=0.10, halo_radius=0.22)
        lbl_lhc = MathTex(r"\text{LHC } (\sim 10^4\text{ GeV})", tex_template=PHYSICS_TEX_TEMPLATE, font_size=23, color=BLUE_GR).next_to(
            dot_lhc, UP, buff=0.16
        )
        lbl_pl = MathTex(r"M_{\text{Pl}} (\sim 10^{19}\text{ GeV})", tex_template=PHYSICS_TEX_TEMPLATE, font_size=23, color=LAVENDER_UV).next_to(
            dot_mpl, UP, buff=0.16
        )
        gap_brace = Brace(Line(LEFT * 4.6, RIGHT * 4.6).move_to(UP * 1.85), DOWN, color=CORAL_ERR, buff=0.12)
        gap_lbl = Text("15 órdenes de magnitud", font="Helvetica Neue", font_size=21, weight=BOLD, color=CORAL_ERR).next_to(
            gap_brace, DOWN, buff=0.1
        )

        # 3 píldoras conceptuales abajo (y = -0.85)
        def make_pill(center, title, sub, col):
            box = RoundedRectangle(corner_radius=0.16, width=3.85, height=1.75, stroke_color=col, stroke_width=1.5, fill_color=col, fill_opacity=0.08).move_to(center)
            t = Text(title, font="Helvetica Neue", font_size=20, weight=BOLD, color=col).move_to(center + UP * 0.32)
            s = Text(sub, font="Helvetica Neue", font_size=16, color=TEXT_MUTED).move_to(center + DOWN * 0.25)
            return VGroup(box, t, s)

        p1 = make_pill(LEFT * 4.25 + DOWN * 0.95, "Problema del tiempo", "Ausencia de reloj externo", GOLD_QM)
        p2 = make_pill(ORIGIN + DOWN * 0.95, "Observables invariantes", "Invariancia bajo difeomorfismos", BLUE_GR)
        p3 = make_pill(RIGHT * 4.25 + DOWN * 0.95, "Límite clásico", "Recuperar métrica suave", MINT_EFT)

        self.play(Create(scale_bar), FadeIn(dot_lhc, dot_mpl, lbl_lhc, lbl_pl), GrowFromCenter(gap_brace), FadeIn(gap_lbl), run_time=2.4)
        self.play(LaggedStart(FadeIn(p1, shift=UP * 0.2), FadeIn(p2, shift=UP * 0.2), FadeIn(p3, shift=UP * 0.2), lag_ratio=0.35), run_time=2.4)
        self.wait_rest(d1, 4.8)

        # --- Beat 2 (s7_02): Dos ventanas experimentales (BMV + Modos B del CMB) ---
        d2 = self.seg_dur("s7_02", 14.0)
        self.play(FadeOut(VGroup(scale_bar, dot_lhc, dot_mpl, lbl_lhc, lbl_pl, gap_brace, gap_lbl, p1, p2, p3)), run_time=0.8)

        # Panel Izquierdo: Interferometría BMV
        box_bmv = RoundedRectangle(corner_radius=0.18, width=5.9, height=4.8, stroke_color=GOLD_QM, stroke_width=1.5, fill_color=GOLD_QM, fill_opacity=0.05).move_to(LEFT * 3.25 + UP * 0.1)
        t_bmv = Text("Entrelazamiento gravitacional (BMV)", font="Helvetica Neue", font_size=20, weight=BOLD, color=GOLD_QM).move_to(box_bmv.get_top() + DOWN * 0.34)

        def make_diamond(center):
            pts = [center + DOWN * 1.1, center + LEFT * 0.72, center + UP * 1.1, center + RIGHT * 0.72, center + DOWN * 1.1]
            return VMobject(stroke_color=BLUE_GR, stroke_width=2.2).set_points_as_corners(pts)

        cb = box_bmv.get_center() + UP * 0.15
        dia_l = make_diamond(cb + LEFT * 1.15)
        dia_r = make_diamond(cb + RIGHT * 1.15)
        ent_wave = wavy_line(cb + LEFT * 0.43, cb + RIGHT * 0.43, n_waves=4.0, amplitude=0.08, color=GOLD_QM, stroke_width=3.0)
        d_lbl = MathTex(r"d", tex_template=PHYSICS_TEX_TEMPLATE, font_size=22, color=GOLD_QM).next_to(ent_wave, UP, buff=0.08)
        bmv_eq = MathTex(r"\Delta\phi = \frac{G m^2 t}{\hbar d}", tex_template=PHYSICS_TEX_TEMPLATE, font_size=30, color=GOLD_QM).move_to(box_bmv.get_bottom() + UP * 0.55)

        # Panel Derecho: Modos B del CMB (patrón spin-2 real con rotacional no nulo)
        box_cmb = RoundedRectangle(corner_radius=0.18, width=5.9, height=4.8, stroke_color=BLUE_GR, stroke_width=1.5, fill_color=BLUE_GR, fill_opacity=0.05).move_to(RIGHT * 3.25 + UP * 0.1)
        t_cmb = Text("Modos B primordiales (CMB)", font="Helvetica Neue", font_size=20, weight=BOLD, color=BLUE_GR).move_to(box_cmb.get_top() + DOWN * 0.34)

        cc = box_cmb.get_center() + DOWN * 0.05
        b_modes = VGroup()
        for ring_r, n_seg, col in [(0.55, 8, GOLD_QM), (1.05, 14, CYAN_SOFT), (1.55, 20, BLUE_GR)]:
            for a in np.linspace(0, TAU, n_seg, endpoint=False):
                pos = cc + ring_r * np.array([np.cos(a), np.sin(a), 0])
                # Orientación a +45° respecto al vector radial -> patrón B-mode helicoidal
                theta = a + PI / 4
                seg = Line(
                    pos - 0.16 * np.array([np.cos(theta), np.sin(theta), 0]),
                    pos + 0.16 * np.array([np.cos(theta), np.sin(theta), 0]),
                    stroke_color=col,
                    stroke_width=2.6,
                )
                b_modes.add(seg)
        cmb_sub = Text("Ondas gravitacionales cuánticas primordiales", font="Helvetica Neue", font_size=17, color=TEXT_MUTED).move_to(
            box_cmb.get_bottom() + UP * 0.42
        )

        self.play(
            Create(box_bmv),
            FadeIn(t_bmv),
            Create(dia_l),
            Create(dia_r),
            Create(ent_wave),
            FadeIn(d_lbl),
            Write(bmv_eq),
            run_time=2.6,
        )
        self.play(
            Create(box_cmb),
            FadeIn(t_cmb),
            LaggedStart(*[Create(s) for s in b_modes], lag_ratio=0.02),
            FadeIn(cmb_sub),
            run_time=2.6,
        )
        self.wait_rest(d2, 6.0)

        # --- Beat 3 (s7_03): Mapa final de la serie ---
        d3 = self.seg_dur("s7_03", 15.5)
        self.play(
            FadeOut(VGroup(box_bmv, t_bmv, dia_l, dia_r, ent_wave, d_lbl, bmv_eq, box_cmb, t_cmb, b_modes, cmb_sub)),
            run_time=0.8,
        )

        closing_q = Text(
            "¿Emerge el espacio-tiempo de leyes cuánticas más profundas?",
            font="Helvetica Neue",
            font_size=28,
            weight=BOLD,
            color=TEXT_MAIN,
        ).move_to(UP * 2.05)

        def make_node(x, num, label, col, active=False):
            r = RoundedRectangle(
                corner_radius=0.16,
                width=2.65,
                height=1.65,
                stroke_color=col,
                stroke_width=2.8 if active else 1.5,
                fill_color=col,
                fill_opacity=0.20 if active else 0.06,
            ).move_to(np.array([x, -0.15, 0]))
            n_txt = Text(num, font="Helvetica Neue", font_size=18, weight=BOLD, color=col).move_to(r.get_top() + DOWN * 0.30)
            l_txt = Text(label, font="Helvetica Neue", font_size=17, color=TEXT_MAIN if active else TEXT_MUTED, line_spacing=1.1).move_to(
                r.get_center() + DOWN * 0.14
            )
            return VGroup(r, n_txt, l_txt)

        n1 = make_node(-4.65, "01", "Gravedad y\nMecánica Cuántica", BLUE_GR, active=True)
        n2 = make_node(-1.55, "02", "Holografía y\nFluido-Gravedad", CYAN_SOFT)
        n3 = make_node(1.55, "03", "Termodinámica del\nEspacio-Tiempo", GOLD_QM)
        n4 = make_node(4.65, "04", "Entrelazamiento\ny Geometría", LAVENDER_UV)

        arr1 = Arrow(n1.get_right(), n2.get_left(), buff=0.08, color=TEXT_MUTED, stroke_width=2.2)
        arr2 = Arrow(n2.get_right(), n3.get_left(), buff=0.08, color=TEXT_MUTED, stroke_width=2.2)
        arr3 = Arrow(n3.get_right(), n4.get_left(), buff=0.08, color=TEXT_MUTED, stroke_width=2.2)

        self.play(FadeIn(closing_q, shift=DOWN * 0.15), run_time=1.6)
        self.play(
            LaggedStart(
                FadeIn(n1, scale=0.95),
                GrowArrow(arr1),
                FadeIn(n2, scale=0.95),
                GrowArrow(arr2),
                FadeIn(n3, scale=0.95),
                GrowArrow(arr3),
                FadeIn(n4, scale=0.95),
                lag_ratio=0.22,
            ),
            run_time=3.2,
        )
        # Pulso luminoso recorriendo la serie
        self.play(
            Indicate(n2, color=CYAN_SOFT, scale_factor=1.05),
            run_time=1.0,
        )
        self.play(
            Indicate(n3, color=GOLD_QM, scale_factor=1.05),
            run_time=1.0,
        )
        self.play(
            Indicate(n4, color=LAVENDER_UV, scale_factor=1.05),
            run_time=1.0,
        )
        self.wait_rest(d3, 8.6, pad=1.2)
        self.play(FadeOut(Group(*[m for m in self.mobjects if isinstance(m, VMobject)])), run_time=1.2)
