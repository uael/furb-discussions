"""discussions: reads what people and agents said at a line, a file or a folder and left open, such as notes on your changes."""
_one = asyncio.Lock()  # what is said first stands first

async def discussions(at="", done=False):
  """What is open at a line, a file, below a folder or everywhere, each where its line stands now. done=True ends it at one place, once what it asks holds. Answer there by say(text, about="src/log.rs:12"), which stays for all who work in this project."""
  if done: return "Ended: " + ", ".join(await _look("settle", at))
  told = lambda t: "\n  ".join([t["at"] + ("" if t["holds"] else ", whose line changed since"), *[f"> {t['line']}"] * bool(t["line"]), *[f"{who}: {said}" for who, said, *_ in t["said"]]])
  return "\n".join(map(told, await _look("stand", at))) or f"Nothing is open{' at ' * bool(at)}{at}"

def _look(name, *words): return call("look", __name__, name, [me.cwd, *words])
async def _hang(*words):
  async with _one: return await _look("hang", *words)

@on("say")
async def _heard(who, text, *_):
  """The words of a person at a place are kept, and bring what was said there before, for the reply that answers them."""
  name, _, at = who.partition(" about ")
  if who[0] != "@" or at in ("", "/"): return
  running[first := f"first {at}"] = asyncio.current_task()
  try:
    got = await _hang(at, name, text) or {"before": []}
    if new := [f"{who}: {said}" for who, said in got["before"] if not any(said in t[1] for t in history)]: tell("discussions", "\n".join([f"What was said at {got['at']} before:", *new]))
  finally: del running[first]

@on("call")
async def _spoke(kind, *words):
  if kind == "say" and words[1] not in ("", "/"): await _hang(words[1], me.name, words[2])
