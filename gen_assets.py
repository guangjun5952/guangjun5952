#!/usr/bin/env python3
"""Generate dark & light LED dot-matrix / Dynamic Island style SVGs for GitHub Profile."""

from pathlib import Path

OUT_DIR = Path(__file__).parent / "assets"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# 5x7 crisp bitmap font for LED matrix panel on the right
FONT_5X7 = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "C": ["01110", "10001", "10000", "10000", "10000", "10001", "01110"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01110", "10001", "10000", "10111", "10001", "10001", "01111"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "J": ["00111", "00010", "00010", "00010", "10010", "10010", "01100"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "2": ["01110", "10001", "00001", "00110", "01000", "10000", "11111"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "0": ["01110", "10011", "10101", "10101", "11001", "10001", "01110"],
    "6": ["01110", "10000", "10000", "11110", "10001", "10001", "01110"],
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    " ": ["000", "000", "000", "000", "000", "000", "000"],
}


def build_led_panel(origin_x: float, origin_y: float, dark: bool) -> str:
    """Build a crisp 39x15 hardware LED dot-matrix display showing 'AI FILM' + 4-channel equalizer."""
    cols, rows = 39, 15
    pitch = 6.45
    r = 1.92

    off_color = "#1B1E26" if dark else "#1F232C"
    # Always render the hardware LED display module itself as a physical dark glass OLED bezel
    bezel_fill = "#0D0F14" if dark else "#111318"
    bezel_stroke = "#262A35" if dark else "#232732"

    # Compose lit pixel map: (col, row) -> color
    lit: dict[tuple[int, int], str] = {}

    def draw_text(text: str, start_c: int, start_r: int, color: str):
        c = start_c
        for ch in text:
            glyph = FONT_5X7.get(ch, FONT_5X7[" "])
            w = len(glyph[0])
            for gr, row_str in enumerate(glyph):
                for gc, bit in enumerate(row_str):
                    if bit == "1":
                        lit[(c + gc, start_r + gr)] = color
            c += w + 1

    # Row 2..8: "AI" (terracotta) + 2-col gap + "FILM" (crisp white) -> spans cols 2..36 cleanly
    draw_text("AI", 2, 2, "#D97757")
    draw_text("FILM", 15, 2, "#F2F4F8")

    # Row 11..13: 32-column balanced 4-agent equalizer bars (8 cols per brand color)
    bar_heights = [
        1, 2, 3, 2, 1, 2, 3, 2,
        2, 3, 2, 1, 2, 3, 2, 1,
        1, 2, 3, 2, 2, 3, 1, 2,
        2, 3, 2, 1, 3, 2, 2, 1,
    ]
    palette = ["#D97757", "#6482FF", "#3B82F6", "#00C48C"]
    for idx, h in enumerate(bar_heights):
        col = 3 + idx
        col_color = palette[idx // 8]
        for step in range(h):
            row = 13 - step
            lit[(col, row)] = col_color

    panel_w = cols * pitch + 20
    panel_h = rows * pitch + 26

    parts = [
        f'<g transform="translate({origin_x}, {origin_y})">',
        f'  <rect x="0" y="0" width="{panel_w:.1f}" height="{panel_h:.1f}" rx="12" fill="{bezel_fill}" stroke="{bezel_stroke}" stroke-width="1.2"/>',
        f'  <rect x="4" y="4" width="{panel_w - 8:.1f}" height="{panel_h - 8:.1f}" rx="9" fill="none" stroke="rgba(255,255,255,0.06)" stroke-width="0.8"/>',
        '  <circle cx="15" cy="13.5" r="2.5" fill="#E54837" class="rec-dot"/>',
        '  <text x="23" y="16.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="8.5" letter-spacing="1.1" fill="#8C93A4">LED MATRIX // 24.000 FPS</text>',
        f'  <text x="{panel_w - 13:.1f}" y="16.5" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="8.5" letter-spacing="0.8" fill="#5D6475">CH-04</text>',
        f'  <clipPath id="ledInnerClip"><rect x="8" y="21" width="{panel_w - 16:.1f}" height="{panel_h - 27:.1f}" rx="6"/></clipPath>',
    ]

    grid_x0 = 13.0
    grid_y0 = 26.0
    for row in range(rows):
        for col in range(cols):
            cx = grid_x0 + col * pitch
            cy = grid_y0 + row * pitch
            color = lit.get((col, row))
            if color:
                parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.2f}" fill="{color}"/>')
            else:
                parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r - 0.35:.2f}" fill="{off_color}"/>')

    # Subtle clipped scanline sweep across the LED matrix
    parts.append(
        f'  <g clip-path="url(#ledInnerClip)"><rect x="-24" y="21" width="24" height="{panel_h - 27:.1f}" fill="url(#scanGrad)" class="scan-bar" opacity="0.11"/></g>'
    )
    parts.append("</g>")
    return "\n".join(parts)


def render_hero(dark: bool) -> str:
    W, H = 900, 276
    bg = "#0A0B0E" if dark else "#F7F8FA"
    border = "#1F232D" if dark else "#DFE3EC"
    dot_bg = "#161922" if dark else "#E1E5EE"
    title_col = "#F5F6F8" if dark else "#111318"
    en_title_col = "#9BA3B4" if dark else "#586073"
    sub_col = "#B7BECA" if dark else "#3E4554"
    muted_col = "#6D7486" if dark else "#757D8F"
    kicker_bg = "#141720" if dark else "#ECEFF5"
    kicker_border = "#272C3A" if dark else "#D6DCE8"
    kicker_txt = "#A4ACBE" if dark else "#495163"
    rail_line = "#222633" if dark else "#D7DCE7"
    rail_txt = "#8E96A8" if dark else "#596173"
    corner_col = "#363C4D" if dark else "#B8C0D0"

    led_panel = build_led_panel(origin_x=586, origin_y=78, dark=dark)

    # Dynamic Island notch centered at top
    notch_w = 340
    notch_x = (W - notch_w) / 2

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="光郡 GUANGJUN — Director × AI Video Tooling">
  <defs>
    <pattern id="bgDots" width="12" height="12" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.95" fill="{dot_bg}"/>
    </pattern>
    <linearGradient id="scanGrad" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="cardClip">
      <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="18"/>
    </clipPath>
    <style>
      @keyframes recPulse {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.25; }}
      }}
      @keyframes ledSweep {{
        0% {{ transform: translateX(0px); }}
        100% {{ transform: translateX(300px); }}
      }}
      @keyframes dotBlink1 {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: 0.45; }}
      }}
      @keyframes dotBlink2 {{
        0%, 100% {{ opacity: 0.45; }}
        50% {{ opacity: 1; }}
      }}
      .rec-dot {{ animation: recPulse 2.4s ease-in-out infinite; }}
      .scan-bar {{ animation: ledSweep 5.2s linear infinite; }}
      .a1 {{ animation: dotBlink1 2.0s ease-in-out infinite; }}
      .a2 {{ animation: dotBlink2 2.2s ease-in-out infinite; }}
      .a3 {{ animation: dotBlink1 2.6s ease-in-out infinite; }}
      .a4 {{ animation: dotBlink2 2.4s ease-in-out infinite; }}
    </style>
  </defs>

  <g clip-path="url(#cardClip)">
    <!-- Base surface + crisp dot-matrix substrate -->
    <rect x="0" y="0" width="{W}" height="{H}" fill="{bg}"/>
    <rect x="0" y="0" width="{W}" height="{H}" fill="url(#bgDots)"/>

    <!-- Subtle camera viewfinder corner ticks -->
    <g stroke="{corner_col}" stroke-width="1.3" fill="none" opacity="0.85">
      <path d="M20 34 L20 20 L34 20"/>
      <path d="M{W - 34} 20 L{W - 20} 20 L{W - 20} 34"/>
      <path d="M20 {H - 34} L20 {H - 20} L34 {H - 20}"/>
      <path d="M{W - 34} {H - 20} L{W - 20} {H - 20} L{W - 20} {H - 34}"/>
    </g>

    <!-- Top MacBook Notch / Dynamic Island Capsule -->
    <g transform="translate({notch_x:.1f}, 0)">
      <path d="M0 0 L{notch_w} 0 L{notch_w - 10} 22 Q{notch_w - 14} 32 {notch_w - 26} 32 L26 32 Q14 32 10 22 Z" fill="#0E1015" stroke="#242936" stroke-width="1"/>
      <!-- 4 NotchAgent brand pixel status dots -->
      <rect x="28" y="13" width="6" height="6" rx="1.2" fill="#D97757" class="a1"/>
      <rect x="38" y="13" width="6" height="6" rx="1.2" fill="#6482FF" class="a2"/>
      <rect x="48" y="13" width="6" height="6" rx="1.2" fill="#3B82F6" class="a3"/>
      <rect x="58" y="13" width="6" height="6" rx="1.2" fill="#00C48C" class="a4"/>
      <text x="76" y="19.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" letter-spacing="1.1" fill="#D7DCE6">NOTCH · LIVE STUDIO</text>
      <circle cx="{notch_w - 66}" cy="16" r="3" fill="#E54837" class="rec-dot"/>
      <text x="{notch_w - 57}" y="19.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10" letter-spacing="0.8" fill="#8C94A6">REC</text>
    </g>

    <!-- Left Editorial Typography Column (zero muddy glow, ultra-crisp) -->
    <g transform="translate(42, 62)">
      <!-- Tracking Tag -->
      <rect x="0" y="0" width="258" height="24" rx="5" fill="{kicker_bg}" stroke="{kicker_border}" stroke-width="1"/>
      <circle cx="13" cy="12" r="3" fill="#E54837"/>
      <text x="24" y="15.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600" letter-spacing="1.2" fill="{kicker_txt}">DIRECTOR // AI VIDEO TOOLING</text>

      <!-- Main Name -->
      <text x="0" y="76" font-family="-apple-system, BlinkMacSystemFont, 'PingFang SC', 'Hiragino Sans GB', 'Noto Sans SC', sans-serif" font-size="44" font-weight="700" letter-spacing="2" fill="{title_col}">光郡</text>
      <text x="112" y="75" font-family="Georgia, 'Times New Roman', serif" font-style="italic" font-weight="400" font-size="31" letter-spacing="1" fill="{en_title_col}">Guangjun</text>

      <!-- Crisp Bilingual Positioning -->
      <text x="0" y="110" font-family="-apple-system, BlinkMacSystemFont, 'PingFang SC', 'Hiragino Sans GB', sans-serif" font-size="15.5" font-weight="500" fill="{sub_col}">广告导演 × AI 视频工具创作者 · 把拍片工作流做成开源产品</text>
      <text x="0" y="133" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11.8" fill="{muted_col}">Building AI video workflows, Remotion motion systems &amp; native agent tools.</text>

      <!-- Bottom Workflow Pipeline Rail (cleanly separated connectors, zero line-over-text) -->
      <g transform="translate(0, 166)">
        <circle cx="6" cy="0" r="3.8" fill="#D97757"/>
        <text x="16" y="3.8" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600" fill="{rail_txt}">01 PRE-PRO</text>
        <line x1="94" y1="0" x2="122" y2="0" stroke="{rail_line}" stroke-width="1.2" stroke-dasharray="2.5 3.5"/>

        <circle cx="132" cy="0" r="3.8" fill="#6482FF"/>
        <text x="142" y="3.8" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600" fill="{rail_txt}">02 MOTION &amp; B-ROLL</text>
        <line x1="274" y1="0" x2="300" y2="0" stroke="{rail_line}" stroke-width="1.2" stroke-dasharray="2.5 3.5"/>

        <circle cx="310" cy="0" r="3.8" fill="#3B82F6"/>
        <text x="320" y="3.8" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600" fill="{rail_txt}">03 REVIEW</text>
        <line x1="390" y1="0" x2="414" y2="0" stroke="{rail_line}" stroke-width="1.2" stroke-dasharray="2.5 3.5"/>

        <circle cx="424" cy="0" r="3.8" fill="#00C48C"/>
        <text x="434" y="3.8" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="10.5" font-weight="600" fill="{rail_txt}">04 AGENT HUD</text>
      </g>
    </g>

    <!-- Right Physical LED Dot-Matrix Panel -->
    {led_panel}
  </g>

  <!-- Outer Crisp Frame -->
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="18" fill="none" stroke="{border}" stroke-width="1.2"/>
</svg>
'''


def render_footer(dark: bool) -> str:
    W, H = 900, 44
    bg = "#0A0B0E" if dark else "#F7F8FA"
    border = "#1F232D" if dark else "#DFE3EC"
    dot_bg = "#161922" if dark else "#E1E5EE"
    txt = "#8C94A6" if dark else "#5A6275"
    accent = "#E54837"

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="End of Reel — Guangjun">
  <defs>
    <pattern id="fDots" width="10" height="10" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.8" fill="{dot_bg}"/>
    </pattern>
  </defs>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="10" fill="{bg}" stroke="{border}" stroke-width="1.1"/>
  <rect x="1.5" y="1.5" width="{W - 3}" height="{H - 3}" rx="9.5" fill="url(#fDots)"/>
  <circle cx="22" cy="22" r="3" fill="{accent}"/>
  <text x="34" y="25.5" font-family="ui-monospace, SFMono-Regular, Menlo, monospace" font-size="11" letter-spacing="1.1" fill="{txt}">END OF REEL // HANGZHOU · SHIPPED WITH DIRECTOR STANDARDS</text>
  <rect x="{W - 64}" y="19" width="6" height="6" rx="1.2" fill="#D97757"/>
  <rect x="{W - 53}" y="19" width="6" height="6" rx="1.2" fill="#6482FF"/>
  <rect x="{W - 42}" y="19" width="6" height="6" rx="1.2" fill="#3B82F6"/>
  <rect x="{W - 31}" y="19" width="6" height="6" rx="1.2" fill="#00C48C"/>
</svg>
'''


def main():
    (OUT_DIR / "hero-dark.svg").write_text(render_hero(dark=True), encoding="utf-8")
    (OUT_DIR / "hero-light.svg").write_text(render_hero(dark=False), encoding="utf-8")
    (OUT_DIR / "footer-dark.svg").write_text(render_footer(dark=True), encoding="utf-8")
    (OUT_DIR / "footer-light.svg").write_text(render_footer(dark=False), encoding="utf-8")
    print("Generated 4 SVGs in", OUT_DIR)


if __name__ == "__main__":
    main()
