import base64
import io
from pathlib import Path

SRC_DIR = Path("src")
IMG_PATH = SRC_DIR / "me.png"
SVG_PATH = SRC_DIR / "vaibhav-ascii.svg"

SVG_TEMPLATE = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 600" width="1200" height="600" xml:space="preserve" role="img" aria-label="Vaibhav Pandey animated ASCII banner showcasing AI/ML, RLHF, NLP and CV, LLM Evaluation, AI Agents, and Cybersecurity">
  <title>Vaibhav Pandey in ASCII</title>
  <defs>
    <style>
      text { white-space: pre; font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }
      .ui { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }
      .ascii { font-size: 13px; font-weight: 700; }
      .word text { font-size: 14px; font-weight: 700; }

      /* Progress Bar 0% -> 100% (4s loop: 3s fill + 1s hold) */
      @keyframes barLoad {
        0%   { transform: scaleX(0); animation-timing-function: steps(20, end); }
        75%  { transform: scaleX(1); animation-timing-function: linear; }
        100% { transform: scaleX(1); }
      }
      .barFill {
        transform-origin: 8px 0;
        animation: barLoad 4s infinite;
      }

      @keyframes stLoad  { 0%, 74.9% { visibility: visible; } 75%, 100% { visibility: hidden; } }
      @keyframes stReady { 0%, 74.9% { visibility: hidden; } 75%, 100% { visibility: visible; } }
      .stLoad  { animation: stLoad 4s step-end infinite; }
      .stReady { visibility: hidden; animation: stReady 4s step-end infinite; }

      /* Typewriter Write-In / Hold / Write-Out (2s per skill) */
      @keyframes typeWipe {
        0%   { transform: scaleX(0); animation-timing-function: steps(24, end); }
        30%  { transform: scaleX(1); animation-timing-function: linear; }
        75%  { transform: scaleX(1); animation-timing-function: steps(24, end); }
        95%, 100% { transform: scaleX(0); }
      }
      .wipe {
        transform-origin: 665px 0;
        animation: typeWipe 2s infinite;
      }

      /* Cycling 6 Skills (12s total = 2s each, synced with typeWipe) */
      @keyframes s0 { 0%, 16.66% { visibility: visible; } 16.67%, 100% { visibility: hidden; } }
      @keyframes s1 { 0%, 16.66% { visibility: hidden; } 16.67%, 33.33% { visibility: visible; } 33.34%, 100% { visibility: hidden; } }
      @keyframes s2 { 0%, 33.33% { visibility: hidden; } 33.34%, 50.00% { visibility: visible; } 50.01%, 100% { visibility: hidden; } }
      @keyframes s3 { 0%, 50.00% { visibility: hidden; } 50.01%, 66.66% { visibility: visible; } 66.67%, 100% { visibility: hidden; } }
      @keyframes s4 { 0%, 66.66% { visibility: hidden; } 66.67%, 83.33% { visibility: visible; } 83.34%, 100% { visibility: hidden; } }
      @keyframes s5 { 0%, 83.33% { visibility: hidden; } 83.34%, 100% { visibility: visible; } }

      .s0 { visibility: hidden; animation: s0 12s step-end infinite; }
      .s1 { visibility: hidden; animation: s1 12s step-end infinite; }
      .s2 { visibility: hidden; animation: s2 12s step-end infinite; }
      .s3 { visibility: hidden; animation: s3 12s step-end infinite; }
      .s4 { visibility: hidden; animation: s4 12s step-end infinite; }
      .s5 { visibility: hidden; animation: s5 12s step-end infinite; }

      /* CRT Scan Beam & Blinking Cursor */
      @keyframes scan { from { transform: translateY(-80px); } to { transform: translateY(600px); } }
      @keyframes cur { 0%, 49% { opacity: 1; } 50%, 100% { opacity: 0; } }
      .scan { animation: scan 5s linear infinite; }
      .cur { animation: cur 1s steps(1) infinite; }
    </style>

    <radialGradient id="glow" cx="26%" cy="38%" r="42%">
      <stop offset="0" stop-color="#22d3ee" stop-opacity=".16"/>
      <stop offset="1" stop-color="#22d3ee" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="vig" cx="50%" cy="50%" r="72%">
      <stop offset=".62" stop-color="#000" stop-opacity="0"/>
      <stop offset="1" stop-color="#000" stop-opacity=".75"/>
    </radialGradient>
    <pattern id="lines" width="4" height="3" patternUnits="userSpaceOnUse">
      <rect width="4" height="1" fill="#000" opacity=".25"/>
    </pattern>
    <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset=".5" stop-color="#22d3ee" stop-opacity=".06"/>
      <stop offset="1" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>

    <clipPath id="screen"><rect x="16" y="52" width="1168" height="532" rx="10"/></clipPath>
    <clipPath id="photoClip"><rect x="165" y="64" width="300" height="300" rx="12"/></clipPath>
    <clipPath id="typeClip"><rect class="wipe" x="665" y="215" width="510" height="190"/></clipPath>
    <clipPath id="barClip"><rect class="barFill" x="8" y="68" width="158" height="24"/></clipPath>
  </defs>

  <!-- macOS Terminal Frame -->
  <rect width="1200" height="600" rx="18" fill="#050506"/>
  <rect x=".5" y=".5" width="1199" height="599" rx="18" fill="none" stroke="#27272a"/>
  <circle cx="32" cy="27" r="6" fill="#ff5f57"/>
  <circle cx="52" cy="27" r="6" fill="#febc2e"/>
  <circle cx="72" cy="27" r="6" fill="#28c840"/>
  <text class="ui" x="600" y="32" text-anchor="middle" font-size="13" fill="#a1a1aa">vaibhav-pandey.ascii</text>

  <!-- Screen Content -->
  <g clip-path="url(#screen)">
    <rect x="16" y="52" width="1168" height="532" fill="#020408"/>
    <rect x="16" y="52" width="1168" height="532" fill="url(#glow)"/>

    <!-- LEFT SIDE: Full 1:1 Square Photo + Bottom Identity -->
    <rect x="165" y="64" width="300" height="300" rx="12" fill="#090d16"/>
    <image
      href="data:image/png;base64,__BASE64_IMAGE__"
      x="165" y="64" width="300" height="300"
      preserveAspectRatio="xMidYMid meet"
      clip-path="url(#photoClip)"
    />
    <rect x="165" y="64" width="300" height="300" rx="12" fill="none" stroke="#22d3ee" stroke-width="1.5" stroke-opacity=".45"/>

    <!-- Name & Terminal Bio -->
    <text x="315" y="396" text-anchor="middle" font-size="22" font-weight="700" letter-spacing="2" fill="#67e8f9">VAIBHAV PANDEY</text>
    <text x="315" y="416" text-anchor="middle" font-size="12" fill="#34d399">● IDENTITY VERIFIED</text>

    <g class="ascii" transform="translate(56, 446)">
      <text x="0" y="0" fill="#a1a1aa">&gt; role   : <tspan fill="#f4f4f5">AI / ML &amp; Research Engineer</tspan></text>
      <text x="0" y="22" fill="#a1a1aa">&gt; focus  : <tspan fill="#34d399">RLHF · LLM Eval · CyberSec</tspan></text>
      <text x="0" y="44" fill="#a1a1aa">&gt; build  : <tspan fill="#f4f4f5">AI Agents &amp; Scientific Computing</tspan></text>

      <!-- Empty bar background -->
      <text x="0" y="84" fill="#22d3ee">[░░░░░░░░░░░░░░░░░░░░]</text>
      <!-- Animated 0% -> 100% fill -->
      <text x="0" y="84" fill="#22d3ee" clip-path="url(#barClip)">[████████████████████]</text>

      <!-- Status text synced to bar -->
      <text class="stLoad"  x="182" y="84" fill="#fbbf24">INITIALIZING...</text>
      <text class="stReady" x="182" y="84" fill="#34d399">SYSTEM ONLINE :: READY</text>
    </g>

    <!-- Vertical Divider -->
    <line x1="615" y1="68" x2="615" y2="564" stroke="#27272a" stroke-dasharray="4 4"/>

    <!-- RIGHT SIDE: Terminal Prompt -->
    <text x="665" y="175" font-size="16" font-weight="700" fill="#67e8f9">&gt; vaibhav --top-skills<tspan class="cur">_</tspan></text>

    <!-- Write-In / Write-Out Clipped Skills -->
    <g clip-path="url(#typeClip)">
      <!-- Skill 1: AI / ML -->
      <g class="word s0" fill="#34d399">
        <text x="665" y="245">   █████╗ ██╗     ██╗   ███╗   ███╗██╗     </text>
        <text x="665" y="263">  ██╔══██╗██║    ██╔╝   ████╗ ████║██║     </text>
        <text x="665" y="281">  ███████║██║   ██╔╝    ██╔████╔██║██║     </text>
        <text x="665" y="299">  ██╔══██║██║  ██╔╝     ██║╚██╔╝██║██║     </text>
        <text x="665" y="317">  ██║  ██║██║ ██╔╝      ██║ ╚═╝ ██║███████╗</text>
        <text x="665" y="335">  ╚═╝  ╚═╝╚═╝ ╚═╝       ╚═╝     ╚═╝╚══════╝</text>
        <text class="ui" x="665" y="378" font-size="14" fill="#a1a1aa">Artificial Intelligence &amp; Machine Learning</text>
      </g>

      <!-- Skill 2: RLHF -->
      <g class="word s1" fill="#22d3ee">
        <text x="665" y="245">  ██████╗ ██╗     ██╗  ██╗███████╗</text>
        <text x="665" y="263">  ██╔══██╗██║     ██║  ██║██╔════╝</text>
        <text x="665" y="281">  ██████╔╝██║     ███████║█████╗  </text>
        <text x="665" y="299">  ██╔══██╗██║     ██╔══██║██╔══╝  </text>
        <text x="665" y="317">  ██║  ██║███████╗██║  ██║██║     </text>
        <text x="665" y="335">  ╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝     </text>
        <text class="ui" x="665" y="378" font-size="14" fill="#a1a1aa">Reinforcement Learning from Human Feedback</text>
      </g>

      <!-- Skill 3: NLP & CV -->
      <g class="word s2" fill="#a78bfa">
        <text x="665" y="245">  ███╗   ██╗██╗     ██████╗      ██████╗██╗   ██╗</text>
        <text x="665" y="263">  ████╗  ██║██║     ██╔══██╗    ██╔════╝██║   ██║</text>
        <text x="665" y="281">  ██╔██╗ ██║██║     ██████╔╝    ██║     ██║   ██║</text>
        <text x="665" y="299">  ██║╚██╗██║██║     ██╔═══╝     ██║     ╚██╗ ██╔╝</text>
        <text x="665" y="317">  ██║ ╚████║███████╗██║         ╚██████╗ ╚████╔╝ </text>
        <text x="665" y="335">  ╚═╝  ╚═══╝╚══════╝╚═╝          ╚═════╝  ╚═══╝  </text>
        <text class="ui" x="665" y="378" font-size="14" fill="#a1a1aa">Natural Language Processing &amp; Computer Vision</text>
      </g>

      <!-- Skill 4: LLM EVAL -->
      <g class="word s3" fill="#fbbf24">
        <text x="665" y="245">  ██╗     ██╗     ███╗   ███╗    ███████╗██╗   ██╗</text>
        <text x="665" y="263">  ██║     ██║     ████╗ ████║    ██╔════╝██║   ██║</text>
        <text x="665" y="281">  ██║     ██║     ██╔████╔██║    █████╗  ██║   ██║</text>
        <text x="665" y="299">  ██║     ██║     ██║╚██╔╝██║    ██╔══╝  ╚██╗ ██╔╝</text>
        <text x="665" y="317">  ███████╗███████╗██║ ╚═╝ ██║    ███████╗ ╚████╔╝ </text>
        <text x="665" y="335">  ╚══════╝╚══════╝╚═╝     ╚═╝    ╚══════╝  ╚═══╝  </text>
        <text class="ui" x="665" y="378" font-size="14" fill="#a1a1aa">LLM Evaluation &amp; Terminal Benchmarking</text>
      </g>

      <!-- Skill 5: AGENTS -->
      <g class="word s4" fill="#f472b6">
        <text x="665" y="245">   █████╗  ██████╗ ███████╗███╗   ██╗████████╗███████╗</text>
        <text x="665" y="263">  ██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝██╔════╝</text>
        <text x="665" y="281">  ███████║██║  ███╗█████╗  ██╔██╗ ██║   ██║   ███████╗</text>
        <text x="665" y="299">  ██╔══██║██║   ██║██╔══╝  ██║╚██╗██║   ██║   ╚════██║</text>
        <text x="665" y="317">  ██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║   ███████║</text>
        <text x="665" y="335">  ╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝   ╚══════╝</text>
        <text class="ui" x="665" y="378" font-size="14" fill="#a1a1aa">Agentic AI &amp; Codebase Analysis</text>
      </g>

      <!-- Skill 6: CYBERSEC -->
      <g class="word s5" fill="#fb7185">
        <text x="665" y="245">   ██████╗██╗   ██╗██████╗ ███████╗██████╗ </text>
        <text x="665" y="263">  ██╔════╝╚██╗ ██╔╝██╔══██╗██╔════╝██╔══██╗</text>
        <text x="665" y="281">  ██║      ╚████╔╝ ██████╔╝█████╗  ██████╔╝</text>
        <text x="665" y="299">  ██║       ╚██╔╝  ██╔══██╗██╔══╝  ██╔══██╗</text>
        <text x="665" y="317">  ╚██████╗   ██║   ██████╔╝███████╗██║  ██║</text>
        <text x="665" y="335">   ╚═════╝   ╚═╝   ╚═════╝ ╚══════╝╚═╝  ╚═╝</text>
        <text class="ui" x="665" y="378" font-size="14" fill="#a1a1aa">Network Security, Threat Analysis &amp; Ethical Hacking</text>
      </g>
    </g>

    <!-- Unclipped Skill Counter -->
    <text class="ui s0" x="1140" y="490" text-anchor="end" font-size="13" fill="#71717a">01 / 06</text>
    <text class="ui s1" x="1140" y="490" text-anchor="end" font-size="13" fill="#71717a">02 / 06</text>
    <text class="ui s2" x="1140" y="490" text-anchor="end" font-size="13" fill="#71717a">03 / 06</text>
    <text class="ui s3" x="1140" y="490" text-anchor="end" font-size="13" fill="#71717a">04 / 06</text>
    <text class="ui s4" x="1140" y="490" text-anchor="end" font-size="13" fill="#71717a">05 / 06</text>
    <text class="ui s5" x="1140" y="490" text-anchor="end" font-size="13" fill="#71717a">06 / 06</text>

    <!-- CRT Overlays -->
    <rect x="16" y="52" width="1168" height="532" fill="url(#lines)"/>
    <rect x="16" y="52" width="1168" height="532" fill="url(#vig)"/>
    <rect class="scan" x="16" y="0" width="1168" height="80" fill="url(#beam)"/>
  </g>
</svg>
"""


def encode_image(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"Image not found at: {path.resolve()}")

    try:
        from PIL import Image

        with Image.open(path) as img:
            img = img.convert("RGBA")
            img.thumbnail((400, 400), Image.Resampling.LANCZOS)
            buf = io.BytesIO()
            img.save(buf, format="PNG", optimize=True)
            raw = buf.getvalue()
            print(f"Resized & optimized me.png ({img.size[0]}x{img.size[1]}).")
    except ImportError:
        raw = path.read_bytes()
        print("Pillow not installed; embedding original me.png bytes.")

    return base64.b64encode(raw).decode("ascii")


def main() -> None:
    SRC_DIR.mkdir(parents=True, exist_ok=True)
    b64 = encode_image(IMG_PATH)
    final_svg = SVG_TEMPLATE.replace("__BASE64_IMAGE__", b64)
    SVG_PATH.write_text(final_svg, encoding="utf-8")
    size_kb = SVG_PATH.stat().st_size / 1024
    print(f"Done! Generated {SVG_PATH} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()