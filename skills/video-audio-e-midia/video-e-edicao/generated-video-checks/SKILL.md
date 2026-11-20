# Generated Video Feasibility and Frame Check

## Restate the request and test feasibility first

- Restate the request back in three lines before you generate, naming who does what, the layout or split of the frame, and where the voice or audio comes from.

- Treat words such as synchronized, identical, same voice and perfect timing as feasibility risks, and test each one against what the generator can actually do before you build.

- Check what the generator accepts as input, such as text, an image or supplied audio, and say plainly before building when it cannot do what the request needs, for example lip syncing a generated actor to supplied audio.

- Offer the closest buildable version when the exact request is not feasible, and let the user choose it instead of delivering a weaker version as if it matched.

## Build the smallest testable piece first

- Build one short test clip or one panel first when the format, the gesture or the sync is new, and scale only after that test passes the frame check.

- Prefer a reference image or reference clip over a written description when the user needs a specific person, gesture or product to match.

- Generate panels that must move together from one shared source where the tool allows it, rather than generating independent panels and hoping they align.

## Check frames against the requested actions

- Extract frames from the finished video before you deliver it, covering every panel, every named action and every moment where a voice should match a mouth.

- Check each frame against the verbs in the request, not against how polished the video looks, so a finger snap reads as a snap and not a pinched gesture, and the speaking panel is the one whose mouth moves.

- Listen to or inspect the audio track for rhythm and voice quality against the request, and name a mismatch you find instead of letting the user find it.

- Regenerate or rebuild any part that fails this check, and never claim success for a video whose own extracted frames already show the defect.

## Deliver with the limits named

- Name every deviation you found and could not fix in the delivery message, with the second or panel where it sits.

- Distinguish what you requested from the generator, what it produced, and what the frame check verified, in that order.

- Resend a corrected video under a new file name, because an app can keep showing a cached copy of the earlier file under the same name.

- Record a correction the user makes about a gesture, a sync point or a voice as a check for the next generated video, not as a one time fix.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Show the user the short test clip for approval before spending generation on a full length version of a new format.

- Cut a request that needs perfect sync into separately verified clips and join them in editing, when the generator cannot hold the sync on its own.

- Use real footage or a real product photo for the moment that must be exact, and generated clips for the scenes around it.
