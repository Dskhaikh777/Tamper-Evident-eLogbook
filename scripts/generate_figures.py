import os
import shutil
from PIL import Image, ImageDraw, ImageFont

def generate_bw_svg(output_path):
    svg_content = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 760" width="100%" height="100%" style="background:#ffffff; font-family:'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, Helvetica, Arial, sans-serif;">
  <defs>
    <!-- Crisp Print Drop Shadows -->
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="115%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#000000" flood-opacity="0.08"/>
    </filter>
    <filter id="cardShadow" x="-5%" y="-5%" width="110%" height="120%" filterUnits="userSpaceOnUse">
      <feDropShadow dx="0" dy="1.5" stdDeviation="2" flood-color="#000000" flood-opacity="0.05"/>
    </filter>
  </defs>

  <!-- Canvas Background -->
  <rect width="1280" height="760" fill="#ffffff" rx="16"/>
  <rect x="16" y="16" width="1248" height="728" fill="#ffffff" rx="12" stroke="#0f172a" stroke-width="2"/>

  <!-- Top Title Banner -->
  <g transform="translate(64, 46)">
    <rect x="0" y="0" width="220" height="26" rx="13" fill="#f1f5f9" stroke="#334155" stroke-width="1"/>
    <text x="110" y="17" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle" letter-spacing="1">ACCESS CONTROL MATRIX</text>
    <text x="0" y="58" font-size="24" font-weight="800" fill="#000000">Role-to-Function Access Control Architecture</text>
    <text x="0" y="80" font-size="13" font-weight="500" fill="#475569">Cryptographic RBAC segregation enforcing Principle of Least Privilege across system tiers</text>
  </g>

  <!-- 3 Main Columns Container -->
  <g transform="translate(64, 155)">
    <!-- ==================== COLUMN 1: OPERATOR ==================== -->
    <g transform="translate(0, 0)">
      <!-- Outer Card -->
      <rect width="360" height="495" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2" filter="url(#shadow)"/>
      <rect width="360" height="85" rx="14" fill="#f8fafc"/>
      <rect y="70" width="360" height="15" fill="#f8fafc"/>
      <line x1="0" y1="85" x2="360" y2="85" stroke="#0f172a" stroke-width="2"/>

      <!-- Role Header -->
      <rect x="20" y="18" width="48" height="48" rx="12" fill="#0f172a"/>
      <!-- User Icon -->
      <path d="M44 34a6 6 0 1 0 0-12 6 6 0 0 0 0 12zm0 4c-5 0-12 2.5-12 7.5V48h24v-2.5c0-5-7-7.5-12-7.5z" fill="#ffffff"/>
      <text x="80" y="38" font-size="18" font-weight="800" fill="#000000">Operator</text>
      <text x="80" y="56" font-size="12" font-weight="600" fill="#475569">Data Entry &amp; Operations</text>

      <!-- Function Cards -->
      <!-- Item 1: Smart Grid -->
      <g transform="translate(20, 105)">
        <rect width="320" height="78" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.4" filter="url(#cardShadow)"/>
        <rect x="0" y="0" width="8" height="78" rx="4" fill="#0f172a"/>
        <rect x="18" y="14" width="34" height="34" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
        <path d="M27 23h5v5h-5zm11 0h5v5h-5zm-11 11h5v5h-5zm11 0h5v5h-5z" fill="#0f172a"/>
        <text x="62" y="30" font-size="14" font-weight="700" fill="#000000">Smart Grid</text>
        <text x="62" y="47" font-size="11" font-weight="500" fill="#334155">Live monitoring of lab devices &amp; status</text>
        <rect x="62" y="54" width="60" height="16" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
        <text x="92" y="66" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">DEVICE OVERVIEW</text>
      </g>

      <!-- Item 2: Log Activity -->
      <g transform="translate(20, 195)">
        <rect width="320" height="78" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.4" filter="url(#cardShadow)"/>
        <rect x="0" y="0" width="8" height="78" rx="4" fill="#0f172a"/>
        <rect x="18" y="14" width="34" height="34" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
        <path d="M28 36l2-6 10-10 4 4-10 10-6 2zm13-13l-2-2 2-2 2 2-2 2z" fill="#0f172a"/>
        <text x="62" y="30" font-size="14" font-weight="700" fill="#000000">Log Activity</text>
        <text x="62" y="47" font-size="11" font-weight="500" fill="#334155">Submit cryptographically signed event data</text>
        <rect x="62" y="54" width="60" height="16" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
        <text x="92" y="66" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">DATA ENTRY</text>
      </g>

      <!-- Item 3: System Keys -->
      <g transform="translate(20, 285)">
        <rect width="320" height="78" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.4" filter="url(#cardShadow)"/>
        <rect x="0" y="0" width="8" height="78" rx="4" fill="#0f172a"/>
        <rect x="18" y="14" width="34" height="34" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
        <path d="M35 23a5 5 0 0 0-4.9 4H26v3h3v2h2v-2h1.1a5 5 0 1 0 2.9-7zm0 6a2 2 0 1 1 0-4 2 2 0 0 1 0 4z" fill="#0f172a"/>
        <text x="62" y="30" font-size="14" font-weight="700" fill="#000000">System Keys</text>
        <text x="62" y="47" font-size="11" font-weight="500" fill="#334155">Ed25519 client-side keypair generation</text>
        <rect x="62" y="54" width="60" height="16" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
        <text x="92" y="66" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">CRYPTO / AUTH</text>
      </g>

      <!-- Item 4: Generate QR -->
      <g transform="translate(20, 375)">
        <rect width="320" height="78" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.4" filter="url(#cardShadow)"/>
        <rect x="0" y="0" width="8" height="78" rx="4" fill="#0f172a"/>
        <rect x="18" y="14" width="34" height="34" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
        <path d="M26 23h5v5h-5zm0 8h5v5h-5zm8-8h5v5h-5zm5 5h3v3h-3zm-5 3h3v3h-3zm3 3h3v3h-3z" fill="#0f172a"/>
        <text x="62" y="30" font-size="14" font-weight="700" fill="#000000">Generate QR</text>
        <text x="62" y="47" font-size="11" font-weight="500" fill="#334155">High-density payload export for air-gap audit</text>
        <rect x="62" y="54" width="60" height="16" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
        <text x="92" y="66" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">OFFLINE PAYLOAD</text>
      </g>
    </g>

    <!-- ==================== COLUMN 2: AUDITOR ==================== -->
    <g transform="translate(396, 0)">
      <!-- Outer Card -->
      <rect width="360" height="495" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2" filter="url(#shadow)"/>
      <rect width="360" height="85" rx="14" fill="#f1f5f9"/>
      <rect y="70" width="360" height="15" fill="#f1f5f9"/>
      <line x1="0" y1="85" x2="360" y2="85" stroke="#0f172a" stroke-width="2"/>

      <!-- Role Header -->
      <rect x="20" y="18" width="48" height="48" rx="12" fill="#334155"/>
      <!-- Shield / Check Icon -->
      <path d="M44 23l-10 4v8c0 6.5 4.3 12.6 10 14 5.7-1.4 10-7.5 10-14v-8l-10-4zm-1.5 18l-4.5-4.5 2-2 2.5 2.5 5.5-5.5 2 2-7.5 7.5z" fill="#ffffff"/>
      <text x="80" y="38" font-size="18" font-weight="800" fill="#000000">Auditor</text>
      <text x="80" y="56" font-size="12" font-weight="600" fill="#475569">Compliance &amp; Verification</text>

      <!-- Function Cards -->
      <!-- Item 1: Audit Ledger -->
      <g transform="translate(20, 105)">
        <rect width="320" height="98" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.4" filter="url(#cardShadow)"/>
        <rect x="0" y="0" width="8" height="98" rx="4" fill="#334155"/>
        <rect x="18" y="18" width="34" height="34" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
        <path d="M28 23h12v2H28zm0 5h12v2H28zm0 5h8v2H28zm-2-12v18h16V21H26z" fill="#0f172a"/>
        <text x="62" y="33" font-size="14" font-weight="700" fill="#000000">Audit Ledger</text>
        <text x="62" y="50" font-size="11" font-weight="500" fill="#334155">Immutable chronological record view &amp;</text>
        <text x="62" y="65" font-size="11" font-weight="500" fill="#334155">cryptographic timeline examination</text>
        <rect x="62" y="72" width="60" height="16" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
        <text x="92" y="84" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">READ-ONLY LEDGER</text>
      </g>

      <!-- Item 2: Global Integrity Check -->
      <g transform="translate(20, 225)">
        <rect width="320" height="98" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.4" filter="url(#cardShadow)"/>
        <rect x="0" y="0" width="8" height="98" rx="4" fill="#334155"/>
        <rect x="18" y="18" width="34" height="34" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
        <path d="M33 22h-4v3h4c2 0 3 1 3 3s-1 3-3 3h-4v3h4c3.5 0 6-2.5 6-6s-2.5-6-6-6zm-8 8h4v-3h-4c-2 0-3-1-3-3s1-3 3-3h4v-3h-4c-3.5 0-6 2.5-6 6s2.5 6 6 6z" fill="#0f172a"/>
        <text x="62" y="33" font-size="14" font-weight="700" fill="#000000">Global Integrity Check</text>
        <text x="62" y="50" font-size="11" font-weight="500" fill="#334155">End-to-end SHA3-256 chain verification</text>
        <text x="62" y="65" font-size="11" font-weight="500" fill="#334155">and automated break-point detection</text>
        <rect x="62" y="72" width="65" height="16" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
        <text x="94" y="84" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">CHAIN VALIDATION</text>
      </g>

      <!-- Item 3: Air-Gapped Offline Scanner -->
      <g transform="translate(20, 345)">
        <rect width="320" height="98" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.4" filter="url(#cardShadow)"/>
        <rect x="0" y="0" width="8" height="98" rx="4" fill="#334155"/>
        <rect x="18" y="18" width="34" height="34" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
        <path d="M28 24l2-3h6l2 3h4v12H24V24h4zm7 10a4 4 0 1 0 0-8 4 4 0 0 0 0 8z" fill="#0f172a"/>
        <text x="62" y="33" font-size="14" font-weight="700" fill="#000000">Air-Gapped Offline Scanner</text>
        <text x="62" y="50" font-size="11" font-weight="500" fill="#334155">Local camera decoding &amp; standalone</text>
        <text x="62" y="65" font-size="11" font-weight="500" fill="#334155">Ed25519 signature mathematical validation</text>
        <rect x="62" y="72" width="65" height="16" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
        <text x="94" y="84" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">ZERO-NETWORK</text>
      </g>
    </g>

    <!-- ==================== COLUMN 3: ADMIN ==================== -->
    <g transform="translate(792, 0)">
      <!-- Outer Card -->
      <rect width="360" height="495" rx="14" fill="#ffffff" stroke="#0f172a" stroke-width="2" filter="url(#shadow)"/>
      <rect width="360" height="85" rx="14" fill="#e2e8f0"/>
      <rect y="70" width="360" height="15" fill="#e2e8f0"/>
      <line x1="0" y1="85" x2="360" y2="85" stroke="#0f172a" stroke-width="2"/>

      <!-- Role Header -->
      <rect x="20" y="18" width="48" height="48" rx="12" fill="#475569"/>
      <!-- Settings / Sliders Icon -->
      <path d="M43 26a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm-7-2H26v2h10v-2zm18 0h-8v2h8v-2zm-11 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm-7-2H26v2h4v-2zm18 0h-14v2h14v-2z" fill="#ffffff"/>
      <text x="80" y="38" font-size="18" font-weight="800" fill="#000000">Admin</text>
      <text x="80" y="56" font-size="12" font-weight="600" fill="#475569">Governance &amp; Security</text>

      <!-- Function Cards -->
      <!-- Item 1: Admin Control Panel -->
      <g transform="translate(20, 105)">
        <rect width="320" height="78" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.4" filter="url(#cardShadow)"/>
        <rect x="0" y="0" width="8" height="78" rx="4" fill="#475569"/>
        <rect x="18" y="14" width="34" height="34" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
        <path d="M27 24h14v2H27zm0 6h14v2H27zm0 6h14v2H27z" fill="#0f172a"/>
        <text x="62" y="30" font-size="14" font-weight="700" fill="#000000">Admin Control Panel</text>
        <text x="62" y="47" font-size="11" font-weight="500" fill="#334155">Centralized system oversight &amp; settings</text>
        <rect x="62" y="54" width="60" height="16" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
        <text x="92" y="66" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">GOVERNANCE</text>
      </g>

      <!-- Item 2: Provision/Deactivate Users -->
      <g transform="translate(20, 195)">
        <rect width="320" height="78" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.4" filter="url(#cardShadow)"/>
        <rect x="0" y="0" width="8" height="78" rx="4" fill="#475569"/>
        <rect x="18" y="14" width="34" height="34" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
        <path d="M30 28a4 4 0 1 0 0-8 4 4 0 0 0 0 8zm8 2c-3 0-8 1.5-8 4.5V36h16v-1.5c0-3-5-4.5-8-4.5zm-8-2c2 0 4-1 4-3a3 3 0 0 0-3-3" fill="#0f172a"/>
        <text x="62" y="30" font-size="13.5" font-weight="700" fill="#000000">Provision / Deactivate Users</text>
        <text x="62" y="47" font-size="11" font-weight="500" fill="#334155">RBAC user lifecycle &amp; credential control</text>
        <rect x="62" y="54" width="65" height="16" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
        <text x="94" y="66" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">USER LIFECYCLE</text>
      </g>

      <!-- Item 3: Register Hardware -->
      <g transform="translate(20, 285)">
        <rect width="320" height="78" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.4" filter="url(#cardShadow)"/>
        <rect x="0" y="0" width="8" height="78" rx="4" fill="#475569"/>
        <rect x="18" y="14" width="34" height="34" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
        <path d="M29 23h10v10H29zm-3 2h2v2h-2zm0 4h2v2h-2zm14-4h2v2h-2zm0 4h2v2h-2zm-9 9h2v2h-2zm4 0h2v2h-2zm-4-15h2v2h-2zm4 0h2v2h-2z" fill="#0f172a"/>
        <text x="62" y="30" font-size="14" font-weight="700" fill="#000000">Register Hardware</text>
        <text x="62" y="47" font-size="11" font-weight="500" fill="#334155">Device hardware onboarding &amp; pubkey binding</text>
        <rect x="62" y="54" width="65" height="16" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
        <text x="94" y="66" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">ASSET BINDING</text>
      </g>

      <!-- Item 4: SOC Threat Monitor -->
      <g transform="translate(20, 375)">
        <rect width="320" height="78" rx="10" fill="#ffffff" stroke="#334155" stroke-width="1.4" filter="url(#cardShadow)"/>
        <rect x="0" y="0" width="8" height="78" rx="4" fill="#475569"/>
        <rect x="18" y="14" width="34" height="34" rx="8" fill="#f1f5f9" stroke="#94a3b8" stroke-width="1"/>
        <path d="M34 22c-3.3 0-6 2.7-6 6v3h12v-3c0-3.3-2.7-6-6-6zm-7 13h14v2H27zm2-17l-3-3 1.4-1.4 3 3zm10 0l3-3 1.4 1.4-3 3z" fill="#0f172a"/>
        <text x="62" y="30" font-size="14" font-weight="700" fill="#000000">SOC Threat Monitor</text>
        <text x="62" y="47" font-size="11" font-weight="500" fill="#334155">Decoy honey-token intrusion telemetry &amp; alerts</text>
        <rect x="62" y="54" width="65" height="16" rx="4" fill="#f8fafc" stroke="#64748b" stroke-width="1"/>
        <text x="94" y="66" font-size="9" font-weight="700" fill="#0f172a" text-anchor="middle">HONEYPOT SOC</text>
      </g>
    </g>
  </g>

  <!-- Bottom Academic Caption -->
  <g transform="translate(640, 705)">
    <text x="0" y="0" font-size="14" font-weight="800" fill="#000000" text-anchor="middle">Fig. 4.2: Role-to-Function Access Control View</text>
    <text x="0" y="18" font-size="11" font-weight="500" fill="#475569" text-anchor="middle">Mapping of system roles (Operator, Auditor, Admin) to discrete functional capabilities.</text>
  </g>
</svg>
"""
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
    print(f"[SUCCESS] Wrote B&W SVG to {output_path}")


def generate_bw_png(output_path):
    # Render at high resolution (2400 x 1440) for 300 DPI publication quality in grayscale
    width, height = 2400, 1440
    img = Image.new("RGBA", (width, height), (255, 255, 255, 255))
    draw = ImageDraw.Draw(img)

    # Fonts
    font_bold_path = "C:\\Windows\\Fonts\\segoeuib.ttf"
    font_reg_path = "C:\\Windows\\Fonts\\segoeui.ttf"
    font_semi_path = "C:\\Windows\\Fonts\\seguisb.ttf"
    if not os.path.exists(font_semi_path):
        font_semi_path = font_bold_path

    f_title = ImageFont.truetype(font_bold_path, 46)
    f_badge = ImageFont.truetype(font_bold_path, 20)
    f_sub = ImageFont.truetype(font_reg_path, 24)
    f_role_title = ImageFont.truetype(font_bold_path, 34)
    f_role_sub = ImageFont.truetype(font_semi_path, 22)
    f_item_title = ImageFont.truetype(font_bold_path, 26)
    f_item_desc = ImageFont.truetype(font_reg_path, 20)
    f_tag = ImageFont.truetype(font_bold_path, 17)
    f_caption = ImageFont.truetype(font_bold_path, 28)
    f_caption_sub = ImageFont.truetype(font_reg_path, 21)

    # Outer border / frame
    draw.rounded_rectangle([(30, 30), (width - 30, height - 30)], radius=24, fill=(255, 255, 255), outline=(15, 23, 42), width=4)

    # Header section
    draw.rounded_rectangle([(120, 85), (460, 130)], radius=22, fill=(241, 245, 249), outline=(51, 65, 85), width=2)
    draw.text((150, 96), "ACCESS CONTROL MATRIX", font=f_badge, fill=(15, 23, 42))
    draw.text((120, 145), "Role-to-Function Access Control Architecture", font=f_title, fill=(0, 0, 0))
    draw.text((120, 205), "Cryptographic RBAC segregation enforcing Principle of Least Privilege across system tiers", font=f_sub, fill=(71, 85, 105))

    # Grayscale Role definitions
    roles = [
        {
            "name": "Operator",
            "subtitle": "Data Entry & Operations",
            "header_bg": (248, 250, 252),
            "accent": (15, 23, 42),
            "card_border": (15, 23, 42),
            "tag_bg": (248, 250, 252),
            "tag_border": (100, 116, 139),
            "tag_color": (15, 23, 42),
            "items": [
                ("Smart Grid", "Live monitoring of lab devices & equipment status", "DEVICE OVERVIEW"),
                ("Log Activity", "Submit cryptographically signed event data", "DATA ENTRY"),
                ("System Keys", "Ed25519 client-side keypair generation & safety", "CRYPTO / AUTH"),
                ("Generate QR", "High-density payload export for air-gap audit", "OFFLINE PAYLOAD")
            ]
        },
        {
            "name": "Auditor",
            "subtitle": "Compliance & Verification",
            "header_bg": (241, 245, 249),
            "accent": (51, 65, 85),
            "card_border": (15, 23, 42),
            "tag_bg": (248, 250, 252),
            "tag_border": (100, 116, 139),
            "tag_color": (15, 23, 42),
            "items": [
                ("Audit Ledger", "Immutable chronological record view & timeline examination", "READ-ONLY LEDGER"),
                ("Global Integrity Check", "End-to-end SHA3-256 chain recalculation & validation", "CHAIN VALIDATION"),
                ("Air-Gapped Offline Scanner", "Local camera decoding & mathematical Ed25519 signature check", "ZERO-NETWORK"),
            ]
        },
        {
            "name": "Admin",
            "subtitle": "Governance & Security",
            "header_bg": (226, 232, 240),
            "accent": (71, 85, 105),
            "card_border": (15, 23, 42),
            "tag_bg": (248, 250, 252),
            "tag_border": (100, 116, 139),
            "tag_color": (15, 23, 42),
            "items": [
                ("Admin Control Panel", "Centralized system configuration & oversight", "GOVERNANCE"),
                ("Provision / Deactivate Users", "RBAC user lifecycle & credential management", "USER LIFECYCLE"),
                ("Register Hardware", "Device hardware onboarding & pubkey binding", "ASSET BINDING"),
                ("SOC Threat Monitor", "Decoy honey-token intrusion telemetry & alerts", "HONEYPOT SOC")
            ]
        }
    ]

    col_w = 680
    gap = 40
    start_x = 120
    start_y = 265
    col_h = 960

    for i, role in enumerate(roles):
        cx = start_x + i * (col_w + gap)
        # Main Column Background Card
        draw.rounded_rectangle([(cx, start_y), (cx + col_w, start_y + col_h)], radius=24, fill=(255, 255, 255), outline=role["card_border"], width=4)
        # Header banner inside card
        draw.rounded_rectangle([(cx, start_y), (cx + col_w, start_y + 160)], radius=24, fill=role["header_bg"])
        draw.rectangle([(cx, start_y + 130), (cx + col_w, start_y + 160)], fill=role["header_bg"])
        draw.line([(cx, start_y + 160), (cx + col_w, start_y + 160)], fill=role["card_border"], width=3)

        # Role Avatar / Badge
        draw.rounded_rectangle([(cx + 36, start_y + 36), (cx + 124, start_y + 124)], radius=18, fill=role["accent"])
        initial = role["name"][0]
        draw.text((cx + 64, start_y + 48), initial, font=ImageFont.truetype(font_bold_path, 48), fill=(255, 255, 255))

        draw.text((cx + 145, start_y + 46), role["name"], font=f_role_title, fill=(0, 0, 0))
        draw.text((cx + 145, start_y + 92), role["subtitle"], font=f_role_sub, fill=(71, 85, 105))

        # Function items
        items = role["items"]
        if len(items) == 4:
            item_h = 160
            item_gap = 24
            items_start_y = start_y + 185
        else: # 3 items for Auditor
            item_h = 220
            item_gap = 28
            items_start_y = start_y + 195

        for j, (it_title, it_desc, it_tag) in enumerate(items):
            iy = items_start_y + j * (item_h + item_gap)
            # Item Box
            draw.rounded_rectangle([(cx + 30, iy), (cx + col_w - 30, iy + item_h)], radius=16, fill=(255, 255, 255), outline=(51, 65, 85), width=2)
            
            # Left accent bar (Dark)
            draw.rounded_rectangle([(cx + 30, iy), (cx + 42, iy + item_h)], radius=6, fill=role["accent"])

            # Item texts
            draw.text((cx + 58, iy + 24), it_title, font=f_item_title, fill=(0, 0, 0))
            
            # Multi-line handling
            if len(it_desc) > 42:
                split_idx = it_desc.rfind(" ", 0, 44)
                if split_idx == -1: split_idx = 42
                d1 = it_desc[:split_idx]
                d2 = it_desc[split_idx:].strip()
                draw.text((cx + 58, iy + 62), d1, font=f_item_desc, fill=(51, 65, 85))
                draw.text((cx + 58, iy + 90), d2, font=f_item_desc, fill=(51, 65, 85))
                tag_y = iy + 120 if item_h > 160 else iy + 122
            else:
                draw.text((cx + 58, iy + 64), it_desc, font=f_item_desc, fill=(51, 65, 85))
                tag_y = iy + 104 if item_h > 160 else iy + 106

            # Tag pill
            tag_w = int(draw.textlength(it_tag, font=f_tag)) + 24
            draw.rounded_rectangle([(cx + 58, tag_y), (cx + 58 + tag_w, tag_y + 32)], radius=8, fill=role["tag_bg"], outline=role["tag_border"], width=1)
            draw.text((cx + 70, tag_y + 6), it_tag, font=f_tag, fill=role["tag_color"])

    # Bottom caption
    cap_y = 1350
    caption_text = "Fig. 4.2: Role-to-Function Access Control View"
    cap_w = draw.textlength(caption_text, font=f_caption)
    draw.text(((width - cap_w) / 2, cap_y), caption_text, font=f_caption, fill=(0, 0, 0))

    cap_sub = "Mapping of system roles (Operator, Auditor, Admin) to discrete functional capabilities."
    cap_sub_w = draw.textlength(cap_sub, font=f_caption_sub)
    draw.text(((width - cap_sub_w) / 2, cap_y + 38), cap_sub, font=f_caption_sub, fill=(71, 85, 105))

    # Convert to Grayscale (L) or RGB Grayscale
    rgb_img = img.convert("L").convert("RGB")
    rgb_img.save(output_path, dpi=(300, 300), quality=95)
    print(f"[SUCCESS] Wrote B&W PNG to {output_path}")


if __name__ == "__main__":
    docs_dir = os.path.abspath("docs/diagrams")
    os.makedirs(docs_dir, exist_ok=True)
    
    # Overwrite main files so the open svg in editor updates immediately
    svg_main = os.path.join(docs_dir, "fig_4_2_role_to_function.svg")
    png_main = os.path.join(docs_dir, "fig_4_2_role_to_function.png")
    
    # Also save dedicated _bw filenames
    svg_bw = os.path.join(docs_dir, "fig_4_2_role_to_function_bw.svg")
    png_bw = os.path.join(docs_dir, "fig_4_2_role_to_function_bw.png")
    
    generate_bw_svg(svg_main)
    generate_bw_svg(svg_bw)
    
    generate_bw_png(png_main)
    generate_bw_png(png_bw)

    # Also copy to artifact dir so user can preview/embed
    artifact_dir = r"C:\Users\anike\.gemini\antigravity\brain\1eddd9c5-248b-4036-8b2d-14fbb3303174"
    if os.path.exists(artifact_dir):
        shutil.copy(svg_main, os.path.join(artifact_dir, "fig_4_2_role_to_function.svg"))
        shutil.copy(png_main, os.path.join(artifact_dir, "fig_4_2_role_to_function.png"))
        shutil.copy(svg_bw, os.path.join(artifact_dir, "fig_4_2_role_to_function_bw.svg"))
        shutil.copy(png_bw, os.path.join(artifact_dir, "fig_4_2_role_to_function_bw.png"))
        print("[SUCCESS] Copied to artifact directory")
