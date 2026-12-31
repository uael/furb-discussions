"""threads in the window: /threads has what is open at lines, files and calls, and what he says there stays there. The kit git shows it at its line in /changes."""
try: edged
except NameError: edged = lambda ink: {"style": ink, "edge": "bar"}  # furb 0.5.0, which has none

ended = {}  # the last word of each talk that he settled a moment ago, until the session says so too
def folder_(): return view.talk.state.get("cwd") or me.folder
def open_():
  """Each open talk, or None before the first look."""
  those = look(__name__, "stand", folder_())
  return those and [t for t in those if ended.get(t["of"]) != t["said"][-1][2]]
def says(at, said):
  if not said.strip(): raise ValueError("there are no words")
  send("say", text=said.strip(), about=at)
def settles(t):
  ended[t["of"]] = t["said"][-1][2]
  run("await threads({at}, done=True)", at=t["at"], then=lambda got, why: ended.pop(t["of"], None) if why else None)

@draws("talks")
def talks(below):
  """What is open at a line or a file, each as its place, its messages, what settles it and the text of its line, for a view that shows the file. A message of another session has the row 0."""
  got = open_()
  return got if got is None else [(t["at"], [Said(view.talk, (1 << 60) * here, at, who, said, about=t["at"]) for who, said, at, here in t["said"]], lambda t=t: settles(t), t["line"]) for t in got if not t["call"]]

def card(who, said, at, _):
  mine = who == me.who
  return box(column(text((who.lstrip("@"), "bold you" if mine else "bold"), right=("  " + clock(at), "faint")), markdown(said)), **edged("you" if mine else "line"))

class Threads(Sheet):
  title = "Comments"
  """What is open at each place, the newest word last, with the line as it stands now."""
  empty, new = "No comments yet. Type /threads src/log.rs:12 to comment on that line. Everyone in the project sees it", ""
  told = None  # new is the place that he named, until a talk stands there, and told what he said there
  def rows(self):
    those = open_() or []
    if self.new and (t := next((t for t in those if t["at"] == self.new or any(one_[1] == self.told for one_ in t["said"])), None)): self.new, self.at = "", t["of"]
    return [item(self.new, (tailed(homed(self.new), me.width - 14), "bold"), ("sent" if self.told else "new", "dim"), [("enter", "say something there", lambda: self.speaks(self.new))], below=lambda: [text((homed(self.new), "dim"))] * (len(homed(self.new)) > me.width - 14))] * bool(self.new) + [self.row(t) for t in those]
  def row(self, t):
    at, (who, said, when, _) = t["at"], t["said"][-1]
    by, place, said = (f"  {short(who.lstrip('@'), 16)}  " if me.width > 64 else "  ", "dim"), homed(at), unmarked(said)  # a narrow row says below who it was
    right = [("its line changed", "warn") if not t["holds"] else ("no answer yet", "warn") if who[:1] == "@" else (many(len(t["said"]), "comment"), "dim"), ("  " + clock(when), "faint")]
    room = me.width - 10 - measured([by, *right])
    path = tailed(place, max(16, room - min(24, measured([(said, "")]))))
    lines_ = [text(*inks, role="code", cut=True) for inks in by_line(code(t["line"], at.partition(":")[0].rpartition(".")[2]))] if t["line"] else []
    row_ = item(t["of"], [(path, "bold"), by, (short(said, max(9, room - len(path))), "")], right, [("enter", "answer", lambda: self.speaks(at)), ("d", "settle", lambda: settles(t))],
      below=lambda: [*[text((place, "dim"))] * (path != place), *lines_, column(*[card(*one_) for one_ in t["said"]], most=max(4, me.height // 2 - 2), tail=True)], find=" ".join([place, *[one_[n] for one_ in t["said"] for n in (0, 1)]]))
    row_.called = place.lower()  # a search for a place finds it first, though its row shows the end alone
    return row_
  def speaks(self, at):
    def takes(said): says(at, said); self.told = said.strip()
    self.asks("", takes, text="")

@command
def threads(at: "path" = ""):
  """See the open comments at lines, files and calls. With a place, as src/log.rs:12 or bash12, comment there"""
  show_view("Threads", new=at, at=at)
  if at: one("Threads").speaks(at)

@menu("open")
def _(on):
  """What the right button offers on a call, or on a program, which is its only call or all that it did."""
  key_, _, name = on.partition("|")
  if not name and (a := next((a for a in view.talk.acts.values() if a.key == key_), None)): name = a.acts[0].name if len(a.acts) == 1 else a.name
  return [["say something about it", lambda: threads(name)]] if name in view.talk.acts else []
