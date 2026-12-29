#!/usr/bin/env bash
# Checks the plugin's shape and that it is safe to publish. Prints each failure; exits 1 if any.
cd "$(dirname "$0")/.." || exit 1
fail=0
bad() { echo "FAIL: $*"; fail=1; }
warn() { echo "WARN: $*"; }

for f in .claude-plugin/plugin.json .claude-plugin/marketplace.json README.md CONTRIBUTING.md LICENSE THIRD-PARTY.md \
  playbook/START.md playbook/RULES.md playbook/CHECKS.md playbook/OPTIONAL-SKILLS.md \
  playbook/PRINCIPLES.md playbook/MOTION.md playbook/FRAMEWORKS.md \
  playbook/roles/design.md playbook/roles/build.md playbook/roles/launch.md \
  playbook/gates/design.md playbook/gates/build.md playbook/gates/launch.md \
  playbook/templates/PROJECT.md playbook/templates/STATUS.md playbook/templates/BRIEF.md \
  playbook/templates/STORY.md playbook/templates/REPORT.md playbook/templates/FEEDBACK.md \
  playbook/templates/brand/mission.md playbook/templates/brand/voice.md playbook/templates/brand/look.md \
  playbook/templates/brand/audience.md playbook/templates/brand/positioning.md playbook/templates/brand/references.md \
  agents/gate-reviewer.md agents/brand-drafter.md agents/design-critic.md agents/test-writer.md \
  agents/ECC-LICENSE.txt tools/contrast.py tools/scan.py tools/shoot.sh tools/css-audit.py \
  playbook/design/interaction.md playbook/design/consistency.md playbook/design/app-shell.md \
  playbook/film/GUIDE.md playbook/film/craft.md playbook/film/sound.md playbook/film/critic.md \
  playbook/templates/film/TREATMENT.md playbook/templates/film/SOUND.md playbook/templates/film/CRITIQUE.md \
  tools/film/browser.mjs tools/film/capture.mjs tools/film/render.mjs tools/film/master.py tools/film/gate.py \
  examples/film/film.html examples/film/captures/home.png examples/film/captures/home.json; do
  [ -f "$f" ] || bad "missing $f"
done

python3 -c "import json,sys; [json.load(open(p)) for p in sys.argv[1:]]" .claude-plugin/plugin.json .claude-plugin/marketplace.json 2>/dev/null || bad "manifest is not valid JSON"

for r in design build launch; do
  f="skills/$r/SKILL.md"
  [ "$(head -1 "$f")" = "---" ] || bad "$f does not start with frontmatter"
  grep -qx "name: $r" "$f" || bad "$f name is not $r"
  grep -qE '^description: .{40,}' "$f" || bad "$f has no description"
  grep -qF 'playbook/START.md' "$f" || bad "$f does not point at playbook/START.md"
done
for f in agents/*.md; do
  [ "$(head -1 "$f")" = "---" ] || bad "$f does not start with frontmatter"
  grep -qE '^name: ' "$f" || bad "$f has no name"
done
for name in $(grep -hoE 'agents/[a-z0-9-]+\.md' skills/*/SKILL.md playbook/START.md playbook/roles/*.md | sort -u); do
  [ -f "$name" ] || bad "named but missing: $name"
done

for h in "## 1. Find the project" "## 2. Read" "## 3. Say what you loaded" "## 4. Set up or fill a missing brand" "## 5. Take the ask" "## 6. Do the job" "## 7. Pass the gate, then a fresh reviewer" "## 8. Report" "## 9. Close out"; do
  grep -qF "$h" playbook/START.md || bad "START.md lacks: $h"
done
for must in "Do not push to the main branch" "Never overwrite a brand file" "never write a mission for them"; do
  grep -qF "$must" playbook/START.md || bad "START.md lost the line: $must"
done

for f in playbook/roles/*.md; do
  for s in "## Read first" "## How a job runs" "## What good looks like" "## Skills to use"; do
    grep -qF "$s" "$f" || bad "$f lacks section: $s"
  done
done
for f in playbook/gates/*.md; do
  bad_lines=$(grep -vE '^(#|> |- \[ \] |  |$)' "$f" | head -3)
  [ -z "$bad_lines" ] || bad "$f has lines that are not headings or '- [ ]' items: $bad_lines"
done

# every playbook file named in backticks exists
for name in $(grep -rhoE '`(roles|gates|templates|design|film)/[A-Za-z/._-]+\.md`|`(START|RULES|CHECKS|OPTIONAL-SKILLS|PRINCIPLES|MOTION|FRAMEWORKS)\.md`' playbook skills | tr -d '`' | sort -u); do
  [ -f "playbook/$name" ] || bad "named but missing: playbook/$name"
done

# nothing private or machine-specific
hits=$(grep -rnE '/Users/|/home/[a-z]|C:\\\\Users' --include='*.md' --include='*.json' --include='*.py' --include='*.sh' . | grep -v '^./tests/check.sh' | head -5)
[ -z "$hits" ] || bad "machine paths: $hits"
# optional: PRIVATE_WORDS=/path/to/list.txt (one word per line, kept outside this repo)
if [ -n "${PRIVATE_WORDS:-}" ] && [ -f "$PRIVATE_WORDS" ]; then
  while IFS= read -r w; do
    [ -z "$w" ] && continue
    h=$(grep -rniF --exclude-dir=.git -- "$w" . | head -3)
    [ -z "$h" ] || bad "private word '$w': $h"
  done < "$PRIVATE_WORDS"
fi
# em dashes in our own text (the ECC checklists in agents/ keep their author's text)
dash=$(grep -rln --include='*.md' $'\xe2\x80\x94' . | grep -vE '^./agents/(typescript|react|swift|database|security|silent-failure|seo)' | tr '\n' ' ')
[ -z "$dash" ] || bad "em dash in: $dash"

# tools run
python3 tools/contrast.py "#000000" "#FFFFFF" >/dev/null || bad "contrast.py fails on black on white"
printf 'Fresh bread at 7.\n' > /tmp/sp-ok.txt; python3 tools/scan.py /tmp/sp-ok.txt >/dev/null || bad "scan.py flags clean text"
printf 'Lorem ipsum\n' > /tmp/sp-bad.txt; python3 tools/scan.py /tmp/sp-bad.txt >/dev/null && bad "scan.py misses lorem ipsum"
printf '.a{font-size:15px;transition:all .3s}\n' > /tmp/sp-bad.css; python3 tools/css-audit.py /tmp/sp-bad.css >/dev/null && bad "css-audit.py misses a raw font size"
printf ':root{--t:16px}.a{font-size:var(--t)}\n' > /tmp/sp-ok.css; python3 tools/css-audit.py /tmp/sp-ok.css >/dev/null || bad "css-audit.py flags clean CSS"
for f in tools/film/*.py; do python3 -c 'import ast,sys; ast.parse(open(sys.argv[1]).read())' "$f" || bad "$f does not parse"; done
if command -v node >/dev/null; then for f in tools/film/*.mjs; do node --check "$f" || bad "$f does not parse"; done; fi
rm -f /tmp/sp-bad.css /tmp/sp-ok.css
rm -f /tmp/sp-ok.txt /tmp/sp-bad.txt

grep -qF '[COPYRIGHT HOLDER]' LICENSE && warn "LICENSE still has [COPYRIGHT HOLDER]: fill it before publishing"
[ $fail -eq 0 ] && echo "All checks passed."
exit $fail
