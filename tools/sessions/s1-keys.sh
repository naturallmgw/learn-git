# s1: Mitu's SSH key (~/.ssh/id_ed25519, no passphrase, comment mitu@example.com), as if made with ssh-keygen.
# The key is derived from a fixed seed so the lesson's signatures and commit ids are the same on every run.
# Needs ssh-keygen (openssh-client) for Git's SSH signing, and python3 with the cryptography package.
command -v ssh-keygen >/dev/null || { echo "s1-keys: ssh-keygen not found (install openssh-client)"; exit 1; }
mkdir -p "$HOME/.ssh" && chmod 700 "$HOME/.ssh"
python3 - "$HOME/.ssh/id_ed25519" <<'PY'
import sys, hashlib
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization as s
k = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b'branch-line s1 demo key for Mitu Akter').digest())
open(sys.argv[1], 'wb').write(k.private_bytes(s.Encoding.PEM, s.PrivateFormat.OpenSSH, s.NoEncryption()))
pub = k.public_key().public_bytes(s.Encoding.OpenSSH, s.PublicFormat.OpenSSH)
open(sys.argv[1] + '.pub', 'w').write(pub.decode() + ' mitu@example.com\n')
PY
chmod 600 "$HOME/.ssh/id_ed25519"; chmod 644 "$HOME/.ssh/id_ed25519.pub"
# a notes repository with one ordinary commit, already on the pretend GitHub
git config --global log.decorate short
ghrepo mitu/notes
mkdir notes && cd notes && git init -q
printf '# Notes\n' > README.md && git add README.md && git commit -qm "Start notes"
git remote add origin https://github.com/mitu/notes.git && git push -q -u origin main
