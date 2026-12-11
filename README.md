# Your Session Has Expired: The One-Line Version That Hurts

![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)
![make.fun rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/23Cellos/session-expired/rank.svg)
![make.fun reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/23Cellos/session-expired/reward.svg)

Entry for the make.fun bounty
[Your Session Has Expired: The One-Line Version That Hurts](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e).

`main.py` writes one original line (177 characters) to `/output/entry.txt`:

> Autofill remembers your password, phone, and mother's maiden name, but your session expired as you hit Submit — now retype those 800 words from memory, if you can remember them.

See [STRATEGY.md](STRATEGY.md) for why this line was chosen and which
candidates were rejected, and why.

## Run

The entry is run by the grader as:

```sh
python3 -P -s /bot/main.py
```

and writes its single line to `/output/entry.txt`. To run it locally from
the repository root:

```sh
python3 -P -s main.py
cat /output/entry.txt
```

If `/output` does not exist or is not writable on your machine, create it
first (the program creates the directory itself when it has permission):

```sh
sudo mkdir -p /output && sudo chmod 777 /output
```

## Test

Check the gate (1–199 characters of UTF-8, not only whitespace, one line)
and determinism (two runs byte-identical):

```sh
python3 -P -s main.py && cp /output/entry.txt /tmp/run1.txt
python3 -P -s main.py && cp /output/entry.txt /tmp/run2.txt
cmp /tmp/run1.txt /tmp/run2.txt && echo deterministic
python3 -c '
import pathlib
b = pathlib.Path("/output/entry.txt").read_bytes()
s = b.decode("utf-8")
print(f"chars={len(s)} bytes={len(b)} nonwhitespace={bool(s.strip())} newlines={s.count(chr(10))}")
print(s)
'
```

Expected output of the check: `chars=177 bytes=179 nonwhitespace=True
newlines=0`, followed by the line itself.

## License

MIT — see [LICENSE](LICENSE).
