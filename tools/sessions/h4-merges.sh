# The calculator again, but every feature came in through a merged branch.
# The bug ("Read commas as decimal points") is the middle commit of the decimals branch.
mkdir team-calc && cd team-calc && git init -q
printf '# calc\n\nA tiny command-line calculator.\n' > README.md
git add README.md && git commit -qm "Start calculator project"
cat > calc.py <<'EOF'
import sys

OPS = {
    "+": lambda a, b: a + b,
}


def number(text):
    return float(text.replace(",", ""))


def main(args):
    a, op, b = args
    print(f"{OPS[op](number(a), number(b)):g}")


if __name__ == "__main__":
    main(sys.argv[1:])
EOF
git add calc.py && git commit -qm "Add the calculator"
git tag v1.0
feature() { git switch -qc "$1"; }
merge() { git switch -q main && git merge -q --no-ff "$1" -m "Merge branch '$1'" && git branch -qd "$1"; }
feature more-ops
sed -i 's/^    "+": lambda a, b: a + b,$/&\n    "-": lambda a, b: a - b,/' calc.py
git commit -qam "Add subtraction"
sed -i 's/^    "-": lambda a, b: a - b,$/&\n    "x": lambda a, b: a * b,/' calc.py
git commit -qam "Add multiplication"
merge more-ops
feature usage
python3 - <<'EOF'
s = open('calc.py').read()
s = s.replace('def main(args):\n', 'def main(args):\n    if len(args) != 3:\n        sys.exit("usage: calc.py NUMBER OP NUMBER")\n')
open('calc.py', 'w').write(s)
EOF
git commit -qam "Add a usage message"
printf '\nUsage: python3 calc.py NUMBER OP NUMBER\n' >> README.md
git commit -qam "Document usage"
merge usage
feature decimals
printf '\nDecimal commas: 2,5 means 2.5\n' >> README.md
git commit -qam "Plan decimal commas"
sed -i 's/    return float(text.replace(",", ""))/    return float(text.replace(",", "."))/' calc.py
git commit -qam "Read commas as decimal points"
printf '# Changes\n\n- Decimal commas\n' > CHANGES.md
git add CHANGES.md && git commit -qm "Add a changelog"
merge decimals
feature version
python3 - <<'EOF'
s = open('calc.py').read()
s = s.replace('import sys\n', 'import sys\n\nVERSION = "1.1"\n', 1)
open('calc.py', 'w').write(s)
EOF
git commit -qam "Add a version number"
printf '__pycache__/\n' > .gitignore
git add .gitignore && git commit -qm "Ignore Python caches"
merge version
cd ..
