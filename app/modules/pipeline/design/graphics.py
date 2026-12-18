GRAPHICS: dict[str, str] = {
    "grid_glow": """
      <svg width="1080" height="1350" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <pattern id="grid" width="72" height="72" patternUnits="userSpaceOnUse">
            <path d="M 72 0 L 0 0 0 72" fill="none" stroke="var(--pattern-color)" stroke-width="1.5"/>
          </pattern>
          <radialGradient id="glow" cx="85%" cy="15%" r="55%">
            <stop offset="0%" stop-color="var(--accent)" stop-opacity="0.32"/>
            <stop offset="100%" stop-color="var(--accent)" stop-opacity="0"/>
          </radialGradient>
        </defs>
        <rect width="1080" height="1350" fill="url(#grid)"/>
        <rect width="1080" height="1350" fill="url(#glow)"/>
      </svg>
    """,
    "soft_orbs": """
      <div style="position:absolute; width:560px; height:560px; border-radius:50%;
                  background:var(--accent); opacity:0.26; filter:blur(120px);
                  top:-140px; right:-120px;"></div>
      <div style="position:absolute; width:480px; height:480px; border-radius:50%;
                  background:var(--accent-2); opacity:0.22; filter:blur(130px);
                  bottom:-120px; left:-100px;"></div>
    """,
    "dot_matrix": """
      <svg width="1080" height="1350" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <pattern id="dots" width="40" height="40" patternUnits="userSpaceOnUse">
            <circle cx="4" cy="4" r="2.2" fill="var(--pattern-color)"/>
          </pattern>
          <radialGradient id="g2" cx="20%" cy="85%" r="50%">
            <stop offset="0%" stop-color="var(--accent-2)" stop-opacity="0.28"/>
            <stop offset="100%" stop-color="var(--accent-2)" stop-opacity="0"/>
          </radialGradient>
        </defs>
        <rect width="1080" height="1350" fill="url(#dots)"/>
        <rect width="1080" height="1350" fill="url(#g2)"/>
      </svg>
    """,
    "geo_rings": """
      <svg width="1080" height="1350" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg">
        <circle cx="960" cy="180" r="340" fill="none" stroke="var(--accent)" stroke-opacity="0.22" stroke-width="2"/>
        <circle cx="960" cy="180" r="240" fill="none" stroke="var(--accent)" stroke-opacity="0.16" stroke-width="1.5"/>
        <circle cx="120" cy="1220" r="300" fill="none" stroke="var(--accent-2)" stroke-opacity="0.18" stroke-width="2"/>
      </svg>
    """,
    "diagonal_lines": """
      <svg width="1080" height="1350" viewBox="0 0 1080 1350" xmlns="http://www.w3.org/2000/svg">
        <defs>
          <pattern id="diag" width="48" height="48" patternTransform="rotate(45 0 0)" patternUnits="userSpaceOnUse">
            <line x1="0" y1="0" x2="0" y2="48" stroke="var(--pattern-color)" stroke-width="2"/>
          </pattern>
          <radialGradient id="g3" cx="50%" cy="0%" r="60%">
            <stop offset="0%" stop-color="var(--accent)" stop-opacity="0.22"/>
            <stop offset="100%" stop-color="var(--accent)" stop-opacity="0"/>
          </radialGradient>
        </defs>
        <rect width="1080" height="1350" fill="url(#diag)"/>
        <rect width="1080" height="1350" fill="url(#g3)"/>
      </svg>
    """,
}
