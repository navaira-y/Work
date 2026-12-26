# PRODUCTION GUIDE — how to render "I FIRED MYSELF"

This workspace can't *render* a soft-3D Pixar video, but it has produced everything a
render needs to be flawless and on-brand. Use this guide with your 3D/AI-video toolchain.

## 1. Character consistency (the hard part)
Build BOTH characters ONCE from the design sheets, then reuse identically in every scene.
- `assets/character-girl.png` — Girl (glasses ON awake / OFF asleep).
- `assets/character-robot.png` — Robot (matches clauseandcode.com; NO bow, NO orange ball).
Recommended: model/rig in **Blender** (or **Adobe Character Animator** for 2.5D),
export as reusable assets. For AI-video, use **Runway Act-Two** (perform to a static
character render) or **Kling / Luma Dream Machine** (first-frame + motion prompt) —
feed the design sheet as the character reference to lock likeness across shots.

## 2. Scene build order (matches storyboard.md)
1. Black void set; single soft key light; seat + mic prop (no cables/light cones).
2. Import Girl rig → Scenes 2,4,5,7,8. Import Robot rig → Scenes 3,5,6,7,8,9.
3. Animate continuously: no held stills under dialog. Lip-sync jaws to the audio clips.
4. Expression track per line: sassy, tired, annoyed, surprised, hopeful, smug, amazed.
5. Idle layers: blinks, breathing, gesture, walking swing (Scene 5 entrance).

## 3. Audio (already generated in /audio)
| File | Scene | Voice | Line |
|------|-------|-------|------|
| s2_girl | 2 | girl (voice-00) | I fired myself from my own business… |
| s3_host | 3 | host (voice-02) | And what do you have to say about that? |
| s3_robot | 3 | robot (voice-01) | She was replying to clients at midnight… |
| s4_girl | 4 | girl (voice-00) | If I don't reply now… |
| s5a_robot | 5 | robot (voice-01) | Then stop replying… |
| s5b_girl | 5 | girl (voice-00) | You'd answer my clients? At 2 a.m.? |
| s5c_robot | 5 | robot (voice-01) | Girl, sleep… |
| s7a_robot | 7 | robot (voice-01) | Three booked… |
| s7b_girl | 7 | girl (voice-00) | All that while I slept? |
| s8a_girl | 8 | girl (voice-00) | Best decision I ever made. |
| s8b_robot | 8 | robot (voice-01) | She slept. I booked three clients… | [PENDING — generate when speech cap frees]
| s9_robot | 9 | robot (voice-01) | Comment MESS… Handled. | [PENDING — generate when speech cap frees]

Drop each clip on its timecode (see script.md). Add soft ambient pad + tiny UI ticks
in Scene 6 (booking/reminder dings) for the "while you sleep" beat.

## 4. Captions (one line at a time)
Lower-third, rounded friendly font (Poppins / Baloo), soft shadow, ~8% screen height.
Appear on first word, fade on last word. Text per scene in script.md under **CAP**.

## 5. Export
1080×1920, 30fps (or 24fps for filmic slow feel), H.264, ~80s. Safe zones for
Instagram Reels (keep faces/title in center 80%). End card: fade to black + Clause & Code logo.

## 6. Hook & CTA checklist
- Open on red "MYSELF" against black — maximum contrast = scroll stop.
- Pain beat (Scene 4) must read in first 30s to hook owners.
- CTA is spoken AND captioned: **Comment MESS** for the free fix-plan.
