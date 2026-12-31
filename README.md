# Threads

Keeps comments on a line, a file or a command. You, your agents and everyone else in the project see them right there.

<img src="window.webp" width="760" alt="The list of comments. An agent said at line 2 of cart.py that the tax is added there and once more in the checkout. The line stands above its words.">

It's a kit for [furb](https://github.com/uael/furb). In a session, type:

```
/install threads
```

Type `/threads src/log.rs:12`, with a file and a line of yours, and write what you want to say about it. It stays at that line for every session and everyone in the project, and moves along when lines are added above it.

| To | Do |
| --- | --- |
| see everything that is open | type `/threads` |
| answer | press `enter` on a row of that list |
| settle it for everyone | press `d` there |
| talk about a whole file | type `/threads src/log.rs` |
| talk about a command that an agent ran | right-click it and choose `say something about it` |

The agent of your session answers at the same place, after it has read what others said there. You can also ask it `What is still open in src?`.

With the kit [git](https://github.com/uael/furb-git) you see each comment below its line in `/changes` too.

## Limits

- If the line itself is changed, the comment stays at what is left of it and says `its line changed`.
- What you say about a command is only shown in that session.
- Comments are kept on this machine and not in your repository, so a push doesn't share them.
