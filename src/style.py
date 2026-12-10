"""3Blue1Brown-inspired visual system and reusable physics primitives for Manim CE."""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
from manim import *

# --- Palette (3b1b Dark Physics) ---
BG_DARK = "#0E111A"
BLUE_GR = "#58C4DD"       # Relatividad General / Geometría
CYAN_SOFT = "#8CE0F0"     # Destellos geométricos
GOLD_QM = "#F4C430"       # Mecánica Cuántica / Campos / Estados
AMBER_QM = "#FF9F43"      # Acento cuántico cálido
CORAL_ERR = "#FF6B6B"     # Tensión / Divergencia / Ruptura (alto contraste)
MINT_EFT = "#83C167"      # Resultados establecidos / EFT
LAVENDER_UV = "#B189C6"   # Propuestas UV especulativas
TEXT_MAIN = "#ECEFF4"     # Blanco suave de alta legibilidad
TEXT_MUTED = "#94A3B8"    # Etiquetas secundarias
GRID_MUTED = "#334155"    # Grillas contextuales

# Safe canvas bounds (16:9 frame is x in [-7.11, 7.11], y in [-4, 4])
SAFE_Y_MIN = -2.75
SAFE_Y_MAX = 2.85

# Global LaTeX template with amsmath, amssymb, bm
PHYSICS_TEX_TEMPLATE = TexTemplate()
PHYSICS_TEX_TEMPLATE.add_to_preamble(r"\usepackage{amsmath, amssymb, bm}")

ROOT = Path(__file__).resolve().parent.parent
TIMINGS_PATH = ROOT / "audio" / "tema1" / "timings.json"


def apply_global_style():
    config.background_color = BG_DARK


def load_scene_timings(scene_name: str) -> dict | None:
    if not TIMINGS_PATH.exists():
        return None
    data = json.loads(TIMINGS_PATH.read_text(encoding="utf-8"))
    return data.get("scenes", {}).get(scene_name)


def make_status_badge(label: str, color: str) -> VGroup:
    """Discreet epistemological status pill in top-right HUD."""
    txt = Text(label, font="Helvetica Neue", font_size=18, weight=BOLD, color=color)
    bg = RoundedRectangle(
        corner_radius=0.14,
        width=txt.width + 0.42,
        height=txt.height + 0.22,
        stroke_color=color,
        stroke_width=1.4,
        fill_color=color,
        fill_opacity=0.14,
    )
    group = VGroup(bg, txt)
    group.to_corner(UR, buff=0.32)
    return group


def make_units_badge(tex: str = r"\hbar = c = 1,\; (-,+,+,+)") -> VGroup:
    """Discreet units/signature pill in top-left HUD."""
    eq = MathTex(tex, tex_template=PHYSICS_TEX_TEMPLATE, font_size=22, color="#CBD5E1")
    bg = RoundedRectangle(
        corner_radius=0.12,
        width=eq.width + 0.36,
        height=eq.height + 0.20,
        stroke_color="#64748B",
        stroke_width=1.2,
        stroke_opacity=0.75,
        fill_color=BG_DARK,
        fill_opacity=0.85,
    )
    group = VGroup(bg, eq)
    group.to_corner(UL, buff=0.32)
    return group


def make_glow_dot(point=ORIGIN, color=GOLD_QM, radius=0.075, halo_radius=0.22, halo_opacity=0.24) -> VGroup:
    core = Dot(point=point, radius=radius, color=color)
    halo = Circle(radius=halo_radius, stroke_width=0, fill_color=color, fill_opacity=halo_opacity).move_to(point)
    return VGroup(halo, core)


def make_light_cone(pos=ORIGIN, tilt_angle=0.0, size=0.68, color=BLUE_GR, opacity=0.22) -> VGroup:
    """2D spacetime light cone with future arrow, tilted by tilt_angle."""
    left_ray = Line(ORIGIN, np.array([-size, size, 0]), stroke_color=color, stroke_width=2.2)
    right_ray = Line(ORIGIN, np.array([size, size, 0]), stroke_color=color, stroke_width=2.2)
    fill_tri = Polygon(
        ORIGIN,
        np.array([-size, size, 0]),
        np.array([size, size, 0]),
        stroke_width=0,
        fill_color=color,
        fill_opacity=opacity,
    )
    top_cap = Ellipse(width=2 * size, height=0.24 * size, stroke_color=color, stroke_width=1.4, fill_opacity=0.08, fill_color=color)
    top_cap.move_to(np.array([0, size, 0]))
    arrow = Arrow(ORIGIN, np.array([0, size * 0.92, 0]), buff=0, stroke_width=2.0, max_tip_length_to_length_ratio=0.22, color=color)
    cone = VGroup(fill_tri, left_ray, right_ray, top_cap, arrow)
    cone.rotate(tilt_angle, about_point=ORIGIN)
    cone.shift(pos)
    return cone


def wavy_line(p1, p2, n_waves=5.0, amplitude=0.08, color=BLUE_GR, stroke_width=2.5) -> ParametricFunction:
    """Deterministic wavy graviton propagator line between p1 and p2."""
    p1 = np.array(p1, dtype=float)
    p2 = np.array(p2, dtype=float)
    diff = p2 - p1
    length = np.linalg.norm(diff)
    if length < 1e-6:
        return ParametricFunction(lambda t: p1, t_range=[0, 1], color=color)
    u = diff / length
    perp = np.array([-u[1], u[0], 0.0])

    def func(t):
        return p1 + t * diff + amplitude * np.sin(2 * np.pi * n_waves * t) * perp

    return ParametricFunction(func, t_range=[0, 1, 0.01], color=color, stroke_width=stroke_width)


def wavy_circle(center, radius=0.45, n_waves=10, amplitude=0.055, color=BLUE_GR, stroke_width=2.4) -> ParametricFunction:
    """Deterministic wavy graviton loop."""
    center = np.array(center, dtype=float)

    def func(t):
        r = radius + amplitude * np.sin(n_waves * t)
        return center + np.array([r * np.cos(t), r * np.sin(t), 0.0])

    return ParametricFunction(func, t_range=[0, TAU, 0.015], color=color, stroke_width=stroke_width)


class SyncMixin:
    """Helper mixin so scenes align cleanly with generated Qwen3-TTS audio durations."""

    def setup_timings(self, scene_name: str):
        self._timings = load_scene_timings(scene_name)
        self._seg_map = {}
        if self._timings:
            for seg in self._timings["segments"]:
                self._seg_map[seg["id"]] = seg

    def seg_dur(self, seg_id: str, fallback: float = 8.0) -> float:
        if hasattr(self, "_seg_map") and seg_id in self._seg_map:
            return float(self._seg_map[seg_id]["duration"])
        return fallback

    def wait_rest(self, target_dur: float, spent: float, pad: float = 0.45):
        rem = target_dur + pad - spent
        if rem > 0.05:
            self.wait(rem)
