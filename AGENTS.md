# threads: what is said at a place stays there

A word with `about` of a file, a line or a call is kept in `discussions.jsonl` under `$FURB_PROJECT`, and each window and each agent of the project reads it from there.

| Question | Decision | Weight, and the strongest other |
|---|---|---|
| Whose it is | A kit of its own | 86. A part of the kit `git` (55): a thread needs no diff, no commit and no repository, and the notes on a diff are one message that ends once it was sent |
| Its name | `threads`, and what one person writes there is a comment, as its rows count them | 90. `threads` with the title Comments (40): who read one word in the list sought the other in vain. `talks` (60): the window says `talk` of each message |
| Where it stands | A file that is only added to, one write for each row | 88. In the memory of an agent (45): another agent and a person with no agent read nothing. In the log (30): the core then knows of places |
| What names a line | Its number and its text. It stands now at the equal line whose neighbours are the same, and then at the nearest, and says `its line changed` when it is only like it | 87. The number alone (20): the first line that is added above moves each thread to a wrong one. A mark in the file (10): it changes the code |
| Who joins which | A person joins the one at the place as it is now. An agent also the one that had this number before | 84. One rule for both (60): the change of the agent itself moved the line, and its answer then began a second one |
| Who keeps a word of an agent | The agent that spoke, by `@on("call")`, and the one that heard a person | 90. Each agent that heard it (0): it stands there twice |
| What an agent reads | What was said at a place before, once, with the word that brings it there | 85. All that is open at each start (30): it is paid at each reply, and most of it is about other files |
| How it ends | It is settled by `done=True`, or by `d` in the window. The rows stay in the file | 82. It ends with an answer (35): who asked has not said that it holds |
| Several lines | `a.py:12-15` moves with its first line and keeps its length. An agent that names the first line of it joins it | 84. The text of each line (50): one of them changes and all of it is lost |
| A folder, an image, a file that went | The path alone names it, also once the file went. Its end leaves the threads at the lines below it | 85. Only what has text (30): an image is what he most wants to speak of |
| How the agent knows where to answer | The docstring of the kit says it in one line, `say(text, about="src/log.rs:12")` | Before it was one line with the first word of a person at a place (86, against 45 for a text that each agent pays at its start): weigh again when an agent answers elsewhere. Nothing (20): it answers in the talk, and the place stays silent |
| In the talk | One row at its last comment: the place, who spoke, his words, how many comments. A click opens it. A settled one says so, unfolds where it stands, and the command that settled it shows no row | 87. Each comment as a message (40): ten remarks on a diff bury the talk. The row at the first comment (55): the answer comes where nobody looks. No row (15): he does not hear that he was answered |
| While he waits | `main is working on it` with the light of all work, or `waiting for main`. It goes once that agent said anything, there or elsewhere | 80. Until it answers there (45): one that answered in the talk seems to work for ever |

`look.py` alone works out where a line stands now, for the agent and for the window.

The place goes out as it stands when he sends his words, and not as it stood when he began to type: an agent puts lines above it meanwhile, and his answer then began a second thread at another line. `hang` in `look.py` looks again. Lines that come in the last seconds, before the window saw the file, still do that.

A view that shows lines asks `show("talks")` for all that is open, each as its place, its messages, what settles it and the text of its line, as `/changes` of the kit `git` does. It gets `None` for a kit that is off.
