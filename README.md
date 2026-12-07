# Presentation clock

A small web server (Python, no dependencies) that shows a timer for a presentation given by several speakers:

- a **clock** counting up from 00:00 (Start / Pause / Resume / Reset);
- a **colored timeline** below the clock, one block per speaking turn, with a moving cursor;
- the **current speaker**, their slides and the time left in their turn;
- a **"get ready" alert** a few seconds before each change of speaker;
- **overtime** shown in blinking red once the total time has run out.

The page works on phones. Each device runs its own timer (no syncing between devices).

> The interface is in French.

## Run

You need [uv](https://docs.astral.sh/uv/).

```bash
uv run clock
```

Then open **http://localhost:8000**.

Options:

| Option | Default | Purpose |
|---|---|---|
| `--port` | `8000` | Port to listen on |
| `--host` | `0.0.0.0` | `0.0.0.0`: reachable from other devices on the network; `127.0.0.1`: this machine only |

On startup, the terminal also prints the address to open from a phone on the same network. Press `Ctrl+C` to stop.

## Usage

- **Start** starts the timer; the button then becomes **Pause**, then **Reprendre** (Resume). **Reset** goes back to 00:00.
- **Move the cursor**: while the timer is paused (or not started yet), click or drag on the timeline to jump to a given moment.
- **⚙ Edit the plan**: change the turns, the colors and how early the alert appears. The plan is saved in the browser (`localStorage`), so each device keeps its own.

### Plan format

One line per turn, in order: `Speaker  slides  duration`

```
// Speaker  slides  duration
Person_1  1-3    2:05
Person_2  4-6    2:50
Person_1  7-9    2:45
Person_2  10-14  5:25
Person_1  15-20  4:30

Person_1 = #e5484d
Person_2 = #3e7bfa
```

- **Speaker**: a name (several words allowed).
- **slides** (optional): `7` or `4-6`.
- **duration**: how long the turn lasts, not its end time: `2:30`, `90s` or `3min`.
- **Color** (optional): `Name = #rrggbb` or `Name = orange`. Otherwise a color is picked automatically.
- Comments start with `//`.

The **Exemple** button reloads this default plan. The **"Générer le plan avec une IA"** section gives a prompt to paste into an AI chat that knows your presentation: its answer can be pasted straight into the editor.

## Opening it from a phone

With `--host 0.0.0.0` (the default), open `http://<machine-ip>:8000` on the phone. If it doesn't load, check that:

- the machine's **firewall** allows port 8000;
- with **Tailscale**, the ACLs allow the phone to reach the machine on `tcp:8000`, and you use the machine's Tailscale IP (`100.x.y.z`);
- the browser didn't rewrite the address to `https://`.

Over plain `http://` on an IP address, browsers don't let the page keep the screen on: turn off the phone's auto-lock during the talk. (Over HTTPS or on `localhost`, the page keeps the screen on by itself while the timer runs.)

## Layout

```
pyproject.toml                         # uv project, `clock` command
src/clock_presentation/__init__.py     # HTTP server (standard library)
src/clock_presentation/static/         # web page (index.html) and icons
```

## License

MIT, see [LICENSE](LICENSE).
