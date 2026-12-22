# AI robot fight

Four AI models each designed a robot and wrote its brain. The robots fight on a round table in a MuJoCo physics simulation. Fall off and you lose.

Free to run, change and share. No API key needed: the robots are already here.

## Run it

Needs Python 3.12 (tested on Windows 11 with mujoco 3.9.0 and numpy 2.5.5).

```
pip install mujoco==3.9.0 numpy
python watch.py bots/opus56_r1.py bots/gpt_r1.py 1
python watch.py bots/opus56_r2.py bots/gpt_r2.py 1
```

The last number is the seed. It sets the starting angles. `watch.py` runs the fight, then replays it in a 3D window.

Every pair, 100 fights each (round 2):

```
python series.py 100 out.json opus56=bots/opus56_r2.py opus55=bots/opus55_r2.py gpt=bots/gpt_r2.py gemini=bots/gemini_r1.py
```

Two robots, 1,000 more fights: `python thousand.py bots/opus56_r2.py bots/gpt_r2.py`

## Enter your own robot

Give `prompt.txt` to any model, save its Python file in `bots/`, then:

```
python arena.py check bots/yours.py
python watch.py bots/yours.py bots/opus56_r2.py 1
```

The checker limits what a robot file can import and call. It is not a security sandbox. Read a stranger's robot file before you run it.

## Results

Wins out of 300 fights per robot, 100 against each rival.

| Model | Robot | Round 1 | Round 2, after one rebuild |
|---|---|---|---|
| Claude Opus 5.6 | Sir Platypush | 154 | 220 |
| GPT-6.3 Astra | Acid Adder | 292 | 202 |
| Claude Opus 5.5 | SHOVELHEAD | 133 | 166 |
| Gemini 4 Neon | IRON SCARAB | 21 | 12 |

Opus 5.6 against GPT-6.3: 4 to 96 in round 1, 55 to 45 in round 2. A further 1,000 round 2 fights ended 491 to 509, so those two robots are level.

Opus 5.6 against Opus 5.5: 52 to 48, then 66 to 34. A further 1,000 round 2 fights ended 660 to 340.

Every single fight is in `results/`.

## Limits of this test

- One robot per model per round. A second try could come out differently. This is a fun test, not a ranking of the models.
- Opus 5.6 also wrote the arena. The Opus 5.6 that entered was a fresh API call that saw only the prompt, like the others.
- Claude ran over the API, GPT through Codex, Gemini in its app. All on high effort, told not to run code.
- Gemini's app failed twice on the round 2 rebuild, so it fought round 2 with its round 1 robot.
- GPT's first file was rejected for using `getattr`, which the prompt never said was banned. That was the arena's fault and did not count against it.

`PROTOCOL.md` has the rules written before the first fight and the notes made along the way. `prompts/` holds the exact round 2 messages.
