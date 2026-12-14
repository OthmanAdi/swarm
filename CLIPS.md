# How xQc prompts his coding agents

The opening quote in the [README](README.md) is visible on screen. The lines inside the skill are new. These moments shaped how it works.

| Watch | What to listen for | What /swarm does |
| --- | --- | --- |
| [The shorthand, 0:08](https://www.youtube.com/watch?v=j0vFKqkrxbU&t=8s) | He tells the assistant what “swarm” should mean next time. | One command starts delegation. |
| [The garage, 36:05](https://www.youtube.com/watch?v=0uW7fX9J38Y&t=2165s) | One person can build the shell while someone else makes the tools. | Give each worker a separate thing to own. |
| [The long prompt, 0:15](https://www.youtube.com/watch?v=pxlcNnXylAE&t=15s) | He piles up changes while moving around the map. At [4:49](https://www.youtube.com/watch?v=pxlcNnXylAE&t=289s) he still has a mobile requirement. | Listen through the last “also” and turn it into a check. |
| [The sound review, 2:01](https://www.youtube.com/watch?v=hAPS-CSCOu0&t=121s) | The animation stays. The robot sounds like the wrong animal. | Keep what works and ask for an alternative to the specific miss. |
| [The handoff, 2:43](https://www.youtube.com/watch?v=dsKDi7XLJ6E&t=163s) | He expects the next coordinator to take over the work. | Hand over changed files, results and unresolved questions. |
| [The slowdown, 0:09](https://www.youtube.com/watch?v=sfAN5zGrC2w&t=9s) | The excitement about the agent count quickly turns into a request to pause. | Give pause priority. Keep the team small and check capacity. |
| [Show me, 1:36](https://www.youtube.com/watch?v=sOTJA_XfWUA&t=96s) | He asks to see examples of the work. | Rerun the original action and show the result. |

## What changed after a second watch

The loud part is easy to hear. The useful part is what happens after he changes his mind.

- **One person to talk to.** He asks for [a master chat at 26:38](https://www.youtube.com/watch?v=8H6lWUq6MPY&t=1598s). In [another session at 0:04](https://www.youtube.com/watch?v=1no58p8R9xg&t=4s) he hands the job of splitting one long prompt to the coordinator. The lead keeps one list and routes corrections.
- **A place to try the work.** At [9:50](https://www.youtube.com/watch?v=6PB11HC_pzA&t=590s) he wants a batch of models in a test room while the rest keep working. At [38:56](https://www.youtube.com/watch?v=6PB11HC_pzA&t=2336s) he gives a reporting cadence. A checkpoint should say where to look and what to try.
- **A fair comparison.** He asks for [unlabeled side-by-side samples at 5:47](https://www.youtube.com/watch?v=6PB11HC_pzA&t=347s). Later he [rejects a set, then reconsiders the third sound at 1:36](https://www.youtube.com/watch?v=X8cpR7Z7UsM&t=96s). Keep the options identifiable so “actually, three” still means something.
- **The right build.** He spots [old robots and crates at 1:41:07](https://www.youtube.com/watch?v=jNshDparTv8&t=6067s). At [5:32 in a different session](https://www.youtube.com/watch?v=1no58p8R9xg&t=332s) he objects to getting a browser game when he expects Unreal. Verify the running target before declaring victory.
- **A result for each request.** Listen to [28:19 through 28:38](https://www.youtube.com/watch?v=8H6lWUq6MPY&t=1699s). He specifies Team Test, then separates the collision fix from the broken handoff. One passing check cannot close both.
- **The whole experience.** In [the gameplay review at 2:19](https://www.youtube.com/watch?v=y08GpkFjYPs&t=139s), the player misses the map and shop around the arena. Test the path into and out of the changed feature. In [the longer session at 4:22:28](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=15748s), the engine is already part of the opening brief.

## The spellbook

At [0:48 in the studio clip](https://www.youtube.com/watch?v=BReOaL7Fdh8&t=48s), xQc explains that a short phrase should call up a shared procedure. His shorthand is contextual.

- [0:16 and 0:38 in the cinematic review](https://www.youtube.com/watch?v=hAPS-CSCOu0&t=16s). He praises the reveal, then worries about adding too much. Later [the sound gets a very different verdict](https://www.youtube.com/watch?v=hAPS-CSCOu0&t=126s).
- [2:29 in the handover video](https://www.youtube.com/watch?v=6PB11HC_pzA&t=149s). He also uses “overcook” for computer load. The right response depends on what he is pointing at.
- [1:00:25 in the long session](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=3625s). A heckler is someone offering an idea from chat. The lead can judge the idea before anybody implements it.
- [6:59 in the compilation](https://www.youtube.com/watch?v=sOTJA_XfWUA&t=419s). He can still hear the notification while the assistant talks about it. That sound is the acceptance test.

## Four clips from [tri (@drahirt)](https://x.com/drahirt)

| Clip | What changed in the skill |
| --- | --- |
| [The translator, 0:15](https://x.com/drahirt/status/2132409581922070632) · [longer conversation, 3:00:50](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=10850s) | xQc describes the missing vocabulary. Lauren Tan explains how to preserve the idea while refining the prompt. `translate` gives the worker a testable instruction. The example is our own. |
| [“Zerg it”, 0:10](https://x.com/drahirt/status/2132225614715502898) · [longer session, 36:01](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=2161s) | xQc asks for ten times the effort. We use that cue for an independent attempt to break the result, within the existing budget. |
| [Version control, 0:13](https://x.com/drahirt/status/2132356629110968430) | Explain what can be recovered and distinguish a local save from publication. |
| [Switching assistants, 0:48](https://x.com/drahirt/status/2131628868721369456) | Give the next agent a precise handoff. If they cannot communicate, say so and provide the short message the user can carry over. |

Two other moments shaped live use. He asks for [visible evidence while the work is still happening](https://www.youtube.com/watch?v=6PB11HC_pzA&t=1733s) and points out [what a live audience must never see](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=7158s). The lead gives a status per real worker and keeps sensitive details off screen.

These are observations about what he asks for. The clips are edited and some moments appear in several uploads. The links point to the source videos. No footage, audio or transcript is bundled with the skill.
