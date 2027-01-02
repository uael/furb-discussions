"""What the kit threads holds, each with its planted fault. In the folder of furb: PYTHONPATH=check uv run -q --no-project -p 3.14 python -B ../furb-threads/check.py
The plays at the end run in the real furb, once that is built: --with pyte before python. One takes the kit git too, from the folder furb-git beside this one"""
import json, os, pathlib, subprocess, sys
import kit

FILES = {".git/HEAD": "", "src/b.py": "a = 1\nb = 2\n\nb = 2\nc = 3\n"}

def asks(w, at, text, who="@ada"):
  """What the agent reads once somebody said this at a place, before it answers."""
  before = len(w.past())
  w.say(text, f"{who} about {at}")
  w.settle()
  return w.past()[before:]
def lists(w, *at): return w.go(f"print(await threads(*{at}))")

def follows(w):
  """What is said at a line stays at it when the file changes, also between lines that are alike"""
  asks(w, "src/b.py:4", "Why two?")
  w.put("src/b.py", "import x\nimport y\n" + FILES["src/b.py"])
  read = lists(w)
  assert "src/b.py:6\n  > b = 2\n  @ada: Why two?" in read, read

def changed(w):
  """A line that was changed is known by what is left of it, and the talk says that it changed"""
  asks(w, "src/b.py:5", "Why three?")
  w.put("src/b.py", "import x\na = 1\nb = 2\n\nb = 2\nc = 3 + 1\n")
  read = lists(w)
  assert "src/b.py:6, whose line changed since" in read, read
  w.put("src/n.py", "\n".join("123456789"))
  asks(w, "src/n.py:3", "Why this one?")
  w.put("src/n.py", "\n".join(["n", "1", "2", "three", *"456789"]))
  read = lists(w, "src/n.py")
  assert "src/n.py:4, whose line changed since" in read, read

def answers(w):
  """An agent answers where it was asked, though its own change moved the line meanwhile"""
  asks(w, "src/b.py:5", "Why three?")
  w.put("src/b.py", "import x\n" + FILES["src/b.py"])
  w.go("say('It is a count', about='src/b.py:5')")
  read = lists(w)
  assert "src/b.py:6\n  > c = 3\n  @ada: Why three?\n  main: It is a count" in read, read
  w.put("src/b.py", "a = 1\nb = 2\nb = 2\nc = 30\n")
  w.go("say('It is thirty now', about='src/b.py:6')")
  read = lists(w)
  assert "src/b.py:4\n  > c = 30\n  @ada: Why three?" in read and "It is thirty now" in read, read

def before(w):
  """The agent reads what others said at that place before it answers there"""
  w.put("home/project/discussions.jsonl", json.dumps({"of": "x", "at": "src/b.py:5", "line": "c = 3", "near": ["b = 2", ""], "who": "@bob", "said": "Three is a guess", "call": "", "by": "other", "time": 1}) + "\n{cut")
  asks(w, "src/b.py:5", "Why three?")
  given = str(w.open[w.last()])
  assert "What was said at src/b.py:5 before" in given and "@bob: Three is a guess" in given, given[-600:]

def together(w):
  """Of many who speak at once each word is kept, also when they are the first in this project"""
  words = [json.dumps([str(w.kits["threads"]), "hang", [".", "src/b.py:1", "@ada", f"word {n}"]]) for n in range(12)]
  those = [subprocess.Popen([sys.executable, "-c", kit.LOOK], stdin=-1, stdout=-1, cwd=w.folder, env=w.env, text=True) for _ in words]
  for one, said in zip(those, words): one.stdin.write(said); one.stdin.close()
  assert not any(one.wait(60) for one in those)
  read = lists(w)
  assert all(f"word {n}\n" in read + "\n" for n in range(12)), read

def ends(w):
  """What is done is open no more, and new words at that place begin a new talk"""
  asks(w, "src/b.py:5", "Why three?")
  assert "Ended: src/b.py:5" in w.go("print(await threads('src/b.py:5', done=True))")
  assert "Nothing is open" in lists(w)
  asks(w, "src/b.py:5", "And why not four?")
  read = lists(w, "src")
  assert "And why not four?" in read and "Why three?" not in read, read

def after(w):
  """The last word of an agent on a talk that it ended begins no new one"""
  asks(w, "src/b.py:5", "Make it four, and end this")
  w.go("await threads('src/b.py:5', done=True); say('It is four now', about='src/b.py:5')")
  assert "Nothing is open" in lists(w)
  w.go("say('This one is never read', about='src/b.py:1')")
  assert "never read" in lists(w)

def calls_(w):
  """A talk hangs on a call too, and stays in the session of that call"""
  w.env["FURB_SESSION"] = "one"
  asks(w, "bash7", "Why did it fail?")
  assert "bash7\n  @ada: Why did it fail?" in lists(w, "bash7")
  w.env["FURB_SESSION"] = "two"
  assert "Nothing is open" in lists(w)

def nowhere(w):
  """Words that are about no file and no call hang nowhere"""
  asks(w, "the weather", "It rains")
  assert "Nothing is open" in lists(w)

LAWS = {follows: ('(beside(n) + (rows[n - 1] == row["line"]), -abs(n - first))', "-abs(n - first)"), changed: [('first), rows[n - 1] == row["line"]', "first), True"), (" and beside(n) == 2", " and 0")],
  answers: ("if of: place = now[of][0]", "if of and now[of][1]: place = now[of][0]"), before: ('f"first {at}"', 'f"later {at}"'), together: ('open(FILE, "a+b")', 'open(FILE, "w+b")'),
  ends: ('open_.pop(row["of"], None)', "pass"), after: ("by == OWN and time.time()", "by != OWN and time.time()"), calls_: ('if said[0]["call"] in ("", OWN)', ""), nowhere: (r""" and not re.fullmatch(r"\S*[./]\S*", at)""", " and False")}

HANGS = r"""threads window 9 | A talk can hang on a place in the code or on a call
$ printf 'def add(a, b):\n  return a - b\n' > b.py
model await bash("echo one two")\nsay("It ran")
model say("It takes b away", about="b.py:2")
say Run it
name (bash\d+) bash reply
model say("Two words, as you see", about="$1")
see It ran
open 120x40
type /threads b.py:2
key enter
see new
type Why minus?
wait 0.3
key enter
see/20 It takes b away
see 2 comments
see Why minus?
see return a - b
$ (echo '# sums'; cat b.py) > c && mv c b.py
window 1
see/20 b.py:3
key d
see No comments yet
key esc
type /threads $1
key enter
see new
type How many?
wait 0.3
key enter
see/20 Two words, as you see
see/20 2 comments
see How many?
key esc
see It ran"""
CHANGES = r"""threads window 9 | What is said at a line stands in /changes at that line for all sessions, and is settled for all
$ printf 'def add(a, b):\n  return a - b\n' > b.py && git add . && git -c user.name=a -c user.email=a@b commit -qm two && sed 's/a - b/a + b/' b.py > c && mv c b.py
model say("It is a sum by its name", about="b.py:2")
open 120x40
type /changes
key enter
see/20 return a + b
key down down down
key a
see Ask at b.py:2
type Why plus?
wait 0.3
key enter
see/20 It is a sum by its name
$ (echo '# sums'; cat b.py) > c && mv c b.py
window 1
see 3 + return a + b ▕ You
$ furb begin second
open 120x40
type /changes
key enter
see/20 3 + return a + b
see 3 + return a + b ▕ You
see It is a sum by its name
key down down down down
see d settle
key d
gone Why plus?
window 1
gone/20 Why plus?
key esc
see 2 comments ✓ settled"""

if __name__ == "__main__":
  here, asked = pathlib.Path(__file__).resolve().parent, sys.argv[1:]
  if not asked: kit.prove(str(here), LAWS, files=FILES)
  from play import prove
  for beside, name, story, fault in (("", "threads.hangs", HANGS, ("send(\"say\", text=said.strip(), about=at)", "send(\"say\", text=said.strip())")), (here.parent / "furb-git", "threads.changes", CHANGES, ('@draws("talks")\n', ""))):
    os.environ["FURB_KITS"] = str(beside)  # each kit that is on beside this one
    if not asked or name in asked: prove(str(here), {name: (story, fault)})
