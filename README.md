# Discussions, a kit of [furb](https://github.com/uael/furb2)

What is said at a line, a file or a call stays there, for each person and each agent who works in this project. A line keeps its talk when the file changes above it.

To begin, type `/install uael/furb-discussions`.

- `/discussions` lists what is open: each place, who spoke last, and below the row the line with all that was said about it. `enter` answers there, and `d` settles it for all.
- `/discussions src/log.rs:12` says something at that line, `/discussions src/log.rs` at the file, and the right button on a call of an agent at that call.
- With the kit [git](https://github.com/uael/furb-git) the talk stands in `/changes` too, below its line, whichever session it began in.

The agent of your session answers at the same place. Before it does, it reads what was said there by others. It can ask what is open below a folder, and settle what holds:

```python
await discussions("src")
await discussions("src/log.rs:12", done=True)
```

A line is found again by its text and the lines around it. One that was changed says `its line changed`, and stays at what is left of it. A talk about a call belongs to the session of that call.

All of it stands in one file, `discussions.jsonl`, in the folder that furb keeps for your project on this machine. Nothing is written into your repository.
