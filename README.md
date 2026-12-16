# app-ngebut
Skill AI untuk optimasi performa: ukur, perbaiki maksimal 3, ukur lagi.

## Pasang (Claude Code)
    git clone <URL-repo> ~/.claude/skills/app-ngebut

## Ukur
    npx lighthouse <URL> --only-categories=performance --output=json --output-path=lh1.json
    python3 scripts/ringkas.py lh1.json

Skenario uji ada di `evals/evals.md` (belum dijalankan).
