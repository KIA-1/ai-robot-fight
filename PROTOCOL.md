# Robot fight: written before any AI saw the prompt (Dec 21 2026)
- Entrants: Claude Opus 5.6, Claude Opus 5.5, GPT-6.3 Astra, and Gemini 4 Neon if its app can be reached. All get `prompt.txt` word for word. Effort: high.
- `arena.py` and `prompt.txt` are frozen (hashes below). Tested only with my own dummy robots in `dummy/`.
- A file that breaks a rule gets the error back, twice at most. After that the entrant is out.
- Round 1: every pair fights 100 times, seeds 1 to 100.
- Round 2: every AI gets the same message with the round 1 table, every robot file and the log of its own fight number 1 against each rival, and may rebuild once. Same limits, same 100 seeds.
- Result: most wins in round 2. Both rounds are reported, whoever wins.
- Fights shown at length are fight number 1 of a pairing. Any other clip shown is labelled with its fight number.
- Opus 5.6 made the arena. The entrant is a fresh Opus 5.6 over the API that knows only the prompt.
adb207bdcba9299a7c63b33ad4ab5e20478ffd314f2a68515e1a83371fae492e *arena.py
8b11704ab95c2cdd0a5c60b11b8bb5d2aa0623fa05ed81709fd59e9897d8ad85 *prompt.txt

## Notes made during the run
- GPT try 1 was rejected for using `getattr`, which my checker blocks for safety but the brief never mentioned. My mistake, so it does not count as one of its two corrections.
- Round 1 done: GPT-6.3 292, Opus 5.6 154, Opus 5.5 133, Gemini 4 Neon 21 (out of 300 each). Files frozen before round 2.
- Gemini runs in its app (Neon, thinking High). It gets the round 2 message as an attached file because the page cannot take that much pasted text.
- Round 2, Opus 5.6 against GPT-6.3: 55 to 45 on the official seeds 1 to 100. Extra check afterwards, 1,000 fights on seeds 1001 to 1500 with both side orders: 491 to 509, so the two are level. The video must say so.
- Extra check, Opus 5.6 against Opus 5.5 in round 2: 660 of 1,000 (seeds 1001 to 1500, both side orders), the same rate as the official 66 to 34.
- Gemini, round 2, try 1: about 20 minutes of thinking, then the app answered "I'm having a hard time fulfilling your request." No code came back, so this is an app failure, not a rule break. It gets the same message one more time. If that fails too, it keeps its round 1 robot for round 2 and the video says so.
- Gemini, round 2, try 2: about 17 minutes of thinking, then "I seem to be encountering an error." Under the rule written before the retry, it fights round 2 with its round 1 robot. The video says so on the final table.
- Round 2 done: Opus 5.6 220, GPT-6.3 202, Opus 5.5 166, Gemini 4 12 (out of 300 each). Opus 5.6 has the most wins. Its lead over GPT-6.3 comes from beating Opus 5.5 more often; head to head they are level on 1,000 extra fights.
