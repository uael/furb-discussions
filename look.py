"""What is said at a line, a file or a call of this project. It stands in one file, to which rows are only added, so two who speak at once lose nothing."""
import difflib, json, os, re, sys, time

FILE, OWN = os.path.join(os.environ.get("FURB_PROJECT", "."), "discussions.jsonl"), os.environ.get("FURB_SESSION", "")

def stand(folder, at=""):
  """Each open thread in the order in which they began, where its line stands now: all, or those at a line, in a file or below a folder."""
  files = Files(folder)
  path, first, _ = files.place(at) if at else ("", 0, 0)
  those = [dict(of=of, now=files.now(said), said=said) for of, said in held()[0].items() if said[0]["call"] in ("", OWN)]
  def fits(now, call):
    p, lo, hi = split(now)
    return not at or now == at if call else not at or path in ("", p) and (not first or lo <= first <= hi) or not first and p.startswith(path + "/")
  return [{"at": files.shown(one["now"][0]), "holds": one["now"][1], "line": one["said"][-1]["line"], "call": bool(one["said"][0]["call"]), "of": one["of"],
    "said": [[row["who"], row["said"], row["time"], row["by"] == OWN] for row in one["said"]]} for one in those if fits(one["now"][0], one["said"][0]["call"])]

def hang(folder, at, who, text):
  """Keep what was said at a place, and give the place as it stands now, with what was said there before. Nothing for words that are about no file and no call."""
  files, (open_, ended) = Files(folder), held()
  path, first, last = files.place(at)
  call = OWN if re.fullmatch(r"[a-z]+\d+", at) and not files.there(path) else ""
  if not call and not files.there(path) and not re.fullmatch(r"\S*[./]\S*", at): return None  # a file that went is a place too
  rows = files.rows(path) if first else []
  named = joined(path, first, last)  # the file can be shorter by now
  if first > len(rows): first = last = 0
  place = at if call else joined(path, first, min(last, len(rows)))
  now = {of: files.now(said) for of, said in open_.items() if said[0]["call"] == call}
  mine = who[:1] != "@"  # an agent answers where it was asked, though its own change moved the line meanwhile, and it may name the first line of several
  of = next((of for of in now if mine and open_[of][-1]["at"] in (place, named) and open_[of][-1]["by"] == OWN), None) or next((of for of in now if now[of][0] == place), None) \
    or next((of for of in now if mine and first and split(now[of][0])[:2] == (path, first)), None)
  by, then = ended.get(place, ("", 0))
  if mine and not of and by == OWN and time.time() - then < 600: return {"at": files.shown(place), "before": []}  # its last word on a talk that it ended begins no new one
  if of: place = now[of][0]
  _, first, _ = (place, 0, 0) if call else split(place)
  line = lambda n: rows[n - 1].strip()[:200] if 0 < n <= len(rows) else ""
  add({"of": of or " ".join(filter(None, (call, place, line(first)))), "at": place, "line": first and line(first) or "", "near": [line(first - 1), line(first + 1)] if first else [], "who": who, "said": text, "call": call, "by": OWN})
  return {"at": files.shown(place), "before": [[row["who"], row["said"]] for row in open_.get(of, [])]}

def settle(folder, at):
  """End what is said at a place, and give the places that ended. The end of what is said of a file leaves what is said at its lines."""
  those = stand(folder, at)
  ends = [one for one in those if one["at"] == at] or [one for one in those if split(at)[1]]
  if not ends: sys.exit("Nothing is open at %s. Open: %s" % (at or "no place", ", ".join(one["at"] for one in stand(folder)) or "nothing"))
  for one in ends: add({"of": one["of"], "done": True, "at": one["at"] if one["call"] else joined(*Files(folder).place(one["at"])), "by": OWN})
  return [one["at"] for one in ends]

def held():
  """The rows of each open thread, and of each place whose last one ended who did that and when."""
  open_, ended = {}, {}
  if not os.path.exists(FILE): return open_, ended
  with open(FILE, encoding="utf-8") as file:
    for line in file:
      try: row = json.loads(line)
      except ValueError: continue  # a kill or a full disk cut it
      if row.get("done"): open_.pop(row["of"], None); ended[row["at"]] = row["by"], row["time"]
      else: open_.setdefault(row["of"], []).append(row)
  return open_, ended

def add(row):
  """In one write behind the last whole row."""
  os.makedirs(os.path.dirname(FILE) or ".", exist_ok=True)
  with open(FILE, "a+b") as file:
    whole = not file.tell() or not file.seek(-1, 2) or file.read(1) == b"\n"
    file.write(b"\n" * (not whole) + json.dumps(dict(row, time=time.time()), ensure_ascii=False).encode() + b"\n")

def split(at):
  """A place as its path and its first and last line, or 0 for all of it."""
  found = re.fullmatch(r"(.+?):(\d+)(?:-(\d+))?", at, re.S)
  return (found[1], int(found[2]), max(int(found[2]), int(found[3] or 0))) if found else (at, 0, 0)
def joined(path, first, last): return path + (":%d" % first) * bool(first) + ("-%d" % last) * (last > first)

class Files:
  """The files as they are now. A path is told from the top of the repository, so each worktree and each folder of it names a place alike."""
  def __init__(self, folder):
    self.folder = self.top = os.path.realpath(os.path.expanduser(folder))
    while not os.path.exists(self.top + "/.git") and len(self.top) > 1: self.top = os.path.dirname(self.top)
    self.read = {}
  def place(self, at):
    path, first, last = split(at)
    path = os.path.normpath(os.path.join(self.folder, os.path.expanduser(path)))
    return os.path.relpath(path, self.top) if path != self.top and path.startswith(self.top.rstrip("/") + "/") and len(self.top) > 1 else path if path != self.top else ".", first, last
  def there(self, path): return os.path.lexists(os.path.join(self.top, path))
  def rows(self, path):
    if path not in self.read:
      self.read[path], real = [], os.path.join(self.top, path)
      if os.path.isfile(real) and os.path.getsize(real) < 8 << 20:
        with open(real, encoding="utf-8", errors="replace") as file: self.read[path] = file.read().split("\n")
    return self.read[path]
  def now(self, said):
    """Where it stands now, and whether its line is still there: the same text between the same lines, and then the nearest one. One that was changed is known by what is left of it."""
    row = said[-1]
    path, first, last = split(row["at"])
    if row["call"] or not first: return row["at"], True
    rows = [one.strip()[:200] for one in self.rows(path)]
    beside = lambda n: sum(0 < k <= len(rows) and rows[k - 1] == one for k, one in ((n - 1, row["near"][0]), (n + 1, row["near"][1])))
    lo = max(0, first - 200)
    like = {row["line"], *difflib.get_close_matches(row["line"], rows[lo:first + 200], 5, 0.6)}
    those = [n for n, one in enumerate(rows, 1) if one in like or abs(n - first) < 200 and any(row["near"]) and beside(n) == 2]  # one that was written anew stands between the same lines
    if not those: return row["at"], False
    n = max(those, key=lambda n: (beside(n) + (rows[n - 1] == row["line"]), -abs(n - first)))
    return joined(path, n, n + last - first), rows[n - 1] == row["line"]
  def shown(self, at):
    """A place as one names it from this folder."""
    path, first, last = split(at)
    real = os.path.join(self.top, path)
    return joined(os.path.relpath(real, self.folder) if (real + "/").startswith(self.folder + "/") else real, first, last) if self.there(path) or "/" in path or "." in path else at
