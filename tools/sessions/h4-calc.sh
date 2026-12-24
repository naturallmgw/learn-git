# A calculator with 16 commits on main. "Accept decimal commas like 2,5" (commit 12) breaks 1,000 + 1.
# "Add powers and remainders" (commit 10) has a syntax error, fixed in the next commit.
mkdir calc && cd calc && git init -q
printf '# calc\n\nA tiny command-line calculator.\n' > README.md
git add README.md && git commit -qm "Start calculator project"
cat > calc.py <<'EOF'
import sys

OPS = {
    "+": lambda a, b: a + b,
}


def number(text):
    return float(text)


def main(args):
    a, op, b = args
    print(f"{OPS[op](number(a), number(b)):g}")


if __name__ == "__main__":
    main(sys.argv[1:])
EOF
git add calc.py && git commit -qm "Add the calculator with addition"
sed -i 's/    return float(text)/    return float(text.replace(",", ""))/' calc.py
git commit -qam "Accept numbers like 1,000"
sed -i 's/^    "+": lambda a, b: a + b,$/&\n    "-": lambda a, b: a - b,/' calc.py
git commit -qam "Add subtraction"
git tag v1.0
sed -i 's/^    "-": lambda a, b: a - b,$/&\n    "x": lambda a, b: a * b,/' calc.py
git commit -qam "Add multiplication"
sed -i 's/^    "x": lambda a, b: a \* b,$/&\n    "\/": lambda a, b: a \/ b,/' calc.py
git commit -qam "Add division"
python3 - <<'EOF'
s = open('calc.py').read()
s = s.replace('    a, op, b = args\n', '    a, op, b = args\n    if op not in OPS:\n        sys.exit(f"unknown operator {op}")\n')
open('calc.py', 'w').write(s)
EOF
git commit -qam "Show an error for unknown operators"
python3 - <<'EOF'
s = open('calc.py').read()
s = s.replace('def main(args):\n', 'def main(args):\n    if len(args) != 3:\n        sys.exit("usage: calc.py NUMBER OP NUMBER")\n')
open('calc.py', 'w').write(s)
EOF
git commit -qam "Add a usage message"
printf '\n## Examples\n\n    python3 calc.py 2 + 3\n    python3 calc.py 7 x 6\n' >> README.md
git commit -qam "Add examples to the README"
sed -i 's/^    "\/": lambda a, b: a \/ b,$/&\n    "^": lambda a, b: a ** b/' calc.py
sed -i 's/^    "^": lambda a, b: a \*\* b$/&\n    "%": lambda a, b: a % b,/' calc.py
git commit -qam "Add powers and remainders"
sed -i 's/^    "^": lambda a, b: a \*\* b$/&,/' calc.py
git commit -qam "Fix missing comma in operator table"
sed -i 's/    return float(text.replace(",", ""))/    return float(text.replace(",", "."))/' calc.py
git commit -qam "Accept decimal commas like 2,5"
sed -i 's/^    "%": lambda a, b: a % b,$/&\n    "\/\/": lambda a, b: a \/\/ b,/' calc.py
git commit -qam "Add whole-number division"
python3 - <<'EOF'
s = open('calc.py').read()
s = s.replace('import sys\n', 'import sys\n\nVERSION = "1.1"\n', 1)
s = s.replace('def main(args):\n', 'def main(args):\n    if args == ["--version"]:\n        print(VERSION)\n        return\n')
open('calc.py', 'w').write(s)
EOF
git commit -qam "Add a --version flag"
printf '# Changes\n\n## 1.1\n\n- More operators\n- A usage message\n' > CHANGES.md
git add CHANGES.md && git commit -qm "Add a changelog"
printf '__pycache__/\n' > .gitignore
git add .gitignore && git commit -qm "Ignore Python caches"
cd ..
