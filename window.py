"""discussions in the window: /discussions has what is open at lines, files and calls, and what he says there stays there. The kit git shows it at its line in /changes."""

ended = {}  # the last word of each talk that he settled a moment ago, until the session says so too
def folder_(): return view.talk.state.get("cwd") or me.folder
def open_():
  """Each open talk, or None before the first look."""
  those = look("discussions", "stand", folder_())
  return those and [t for t in those if ended.get(t["of"]) != t["said"][-1][2]]
def says(at, said):
  if not said.strip(): raise ValueError("there are no words")
  send("say", text=said.strip(), about=at)
def settles(t):
  ended[t["of"]] = t["said"][-1][2]
  run("await discussions({at}, done=True)", at=t["at"], then=lambda got, why: ended.pop(t["of"], None) if why else None)

@draws("talks")
def talks(below):
  """What is open at a line or a file, each as its place, its messages, what settles it and the text of its line, for a view that shows the file. A message of another session has the row 0."""
  got = open_()
  return got if got is None else [(t["at"], [Said(view.talk, (1 << 60) * here, at, who, said, about=t["at"]) for who, said, at, here in t["said"]], lambda t=t: settles(t), t["line"]) for t in got if not t["call"]]

def card(who, said, at, _):
  mine = who == me.who
  return box(column(text((who.lstrip("@"), "bold you" if mine else "bold"), right=("  " + clock(at), "faint")), markdown(said)), edge="bar", style="you" if mine else "line")

class Discussions(Sheet):
  """What is open at each place, the newest word last, with the line as it stands now."""
  empty, new = "Nothing is open. /discussions src/log.rs:12 says something at that line, and it stays there for all", ""
  told = None  # new is the place that he named, until a talk stands there, and told what he said there
  def rows(self):
    those = open_() or []
    if self.new and (t := next((t for t in those if t["at"] == self.new or any(one_[1] == self.told for one_ in t["said"])), None)): self.new, self.at = "", t["of"]
    return [item(self.new, (self.new, "bold"), ("sent" if self.told else "new", "dim"), [("enter", "say something there", lambda: self.speaks(self.new))])] * bool(self.new) + [self.row(t) for t in those]
  def row(self, t):
    at, (who, said, when, _) = t["at"], t["said"][-1]
    right = [("its line changed", "warn") if not t["holds"] else ("no answer yet", "warn") if who[:1] == "@" else (many(len(t["said"]), "comment"), "dim"), ("  " + clock(when), "faint")]
    left = [(at, "bold"), (f"  {who.lstrip('@')}  ", "dim")]
    lines_ = [text(*inks, role="code", cut=True) for inks in by_line(code(t["line"], at.partition(":")[0].rpartition(".")[2]))] if t["line"] else []
    return item(t["of"], [*left, (short(unmarked(said), max(9, me.width - 9 - measured([*left, *right]))), "")], right, [("enter", "answer", lambda: self.speaks(at)), ("d", "settle", lambda: settles(t))],
      below=lambda: [*lines_, column(*[card(*one_) for one_ in t["said"]], most=max(4, me.height // 2 - 2), tail=True)], find=" ".join(one_[1] for one_ in t["said"]))
  def speaks(self, at):
    def takes(said): says(at, said); self.told = said.strip()
    self.asks("", takes, text="")

@command
def discussions(at: "path" = ""):
  """What is said at lines, files and calls. With a place, as src/log.rs:12 or bash12, say something there"""
  show_view("Discussions", new=at, at=at)
  if at: one("Discussions").speaks(at)

@menu("open")
def _(on):
  """What the right button offers on a call, or on a program, which is its only call or all that it did."""
  key_, _, name = on.partition("|")
  if not name and (a := next((a for a in view.talk.acts.values() if a.key == key_), None)): name = a.acts[0].name if len(a.acts) == 1 else a.name
  return [["say something about it", lambda: discussions(name)]] if name in view.talk.acts else []
