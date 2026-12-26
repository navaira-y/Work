#!/usr/bin/env python3
"""Build the Clause & Code 'I FIRED MYSELF' vertical reel (2.5D cutout animation)."""
import os, sys, math, subprocess, argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = "/home/user/Work/clause-and-code-reel"
PROD = os.path.join(ROOT, "assets/prod")
AUDIO = os.path.join(ROOT, "audio")
W, H = 1080, 1920
FPS = 30
DURATION = 82.5
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# ---------- keying (border-color chroma key) ----------
def key_cutout(path, tol=70):
    im = Image.open(path).convert("RGB")
    arr = np.array(im).astype(np.int16)
    h, w = arr.shape[:2]
    b = 40
    border = np.concatenate([arr[:b].reshape(-1,3), arr[-b:].reshape(-1,3),
                             arr[:,:b].reshape(-1,3), arr[:,-b:].reshape(-1,3)])
    med = np.median(border, axis=0)
    dist = np.sqrt(((arr - med)**2).sum(2))
    alpha = np.where(dist > tol, 255, 0).astype(np.uint8)
    alpha = np.array(Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(2)))
    rgba = np.dstack([arr.astype(np.uint8), alpha])
    return Image.fromarray(rgba, "RGBA")

# ---------- background ----------
def make_bg():
    yy, xx = np.mgrid[0:H, 0:W]
    fx, fy = W*0.5, H*0.44
    d = np.sqrt((xx-fx)**2 + (yy-fy)**2)
    spot = np.exp(-(d/540.0)**2)
    light = spot[..., None] * np.array([46.0, 51.0, 64.0], np.float32)
    vg = 0.30 + 0.70*np.exp(-(d/1150.0)**2)
    bg = np.clip(light * vg[..., None], 0, 255).astype(np.uint8)
    return Image.fromarray(bg, "RGB").convert("RGBA")

# ---------- text helpers ----------
def font(sz): return ImageFont.truetype(FONT, sz)

def draw_shadow_text(d, xy, text, fnt, fill, shadow=(0,0,0,180), off=3):
    x, y = xy
    d.text((x+off, y+off), text, font=fnt, fill=shadow)
    d.text((x, y), text, font=fnt, fill=fill)

def draw_caption(canvas, text, t=1.0):
    """Lower-third rounded caption. t in 0..1 fade."""
    d = ImageDraw.Draw(canvas, "RGBA")
    fnt = font(46)
    maxw = W - 220
    # word wrap
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        test = (cur + " " + wd).strip()
        if d.textlength(test, font=fnt) > maxw and cur:
            lines.append(cur); cur = wd
        else:
            cur = test
    if cur: lines.append(cur)
    pad = 26
    lh = fnt.size + 14
    bw = max(d.textlength(l, font=fnt) for l in lines) + pad*2
    bh = lh*len(lines) + pad*2
    bx = (W - bw)/2
    by = H - 250 - bh
    a = int(225 * t)
    d.rounded_rectangle([bx, by, bx+bw, by+bh], radius=26, fill=(14,16,24,a))
    d.rounded_rectangle([bx, by, bx+bw, by+bh], radius=26, outline=(120,200,200, int(120*t)), width=2)
    ty = by + pad
    for ln in lines:
        draw_shadow_text(d, ((W-d.textlength(ln,font=fnt))/2, ty), ln, fnt, (255,255,255,255))
        ty += lh

# ---------- audio envelope (for lip flap) ----------
def envelope(path):
    try:
        p = subprocess.run(["ffmpeg","-i",path,"-ac","1","-ar","8000","-f","s16le","-"],
                           capture_output=True)
        data = np.frombuffer(p.stdout, dtype=np.int16).astype(np.float32)
        if data.size == 0: return np.zeros(1)
        fs = 8000.0/FPS
        n = int(math.ceil(len(data)/fs))
        env = np.zeros(n)
        for i in range(n):
            seg = data[int(i*fs):int((i+1)*fs)]
            env[i] = np.sqrt(np.mean(seg**2)) if seg.size else 0
        m = env.max() or 1
        return env/m
    except Exception:
        return np.zeros(1)

# ---------- placement ----------
def place(canvas, char, cx, base_y, height, angle=0, flip=False):
    cw, ch = char.size
    s = height/ch
    im = char.resize((max(1,int(cw*s)), max(1,int(height))), Image.LANCZOS)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if angle: im = im.rotate(angle, expand=True, resample=Image.LANCZOS)
    x = int(cx - im.width/2); y = int(base_y - im.height)
    canvas.alpha_composite(im, (x, y))
    return (x, y, im.width, im.height)

def mouth(canvas, box, openness, robot=False):
    x, y, w, h = box
    cx = x + w/2
    if robot:
        my = y + h*0.12          # visor mouth
        mw = w*0.07
        mh = h*(0.004 + openness*0.030)
        col = (30,225,210,235)
    else:
        my = y + h*0.175         # girl face mouth
        mw = w*0.055
        mh = h*(0.004 + openness*0.026)
        col = (72,42,50,255)
    d = ImageDraw.Draw(canvas, "RGBA")
    d.ellipse([cx-mw, my-mh, cx+mw, my+mh], fill=col)
    d.line([cx-mw, my-mh*0.4, cx+mw, my-mh*0.4], fill=(0,0,0,70), width=2)

def robot_blink(canvas, box, on):
    if not on: return
    x, y, w, h = box
    by = y + h*0.10
    bw = w*0.22; bh = h*0.05
    d = ImageDraw.Draw(canvas, "RGBA")
    d.rounded_rectangle([x+w/2-bw/2, by, x+w/2+bw/2, by+bh], radius=bh/2, fill=(235,232,220,255))

# ---------- scene timeline ----------
# (start_sec, clip_file)  -> audio schedule
SCHED = [
    (6.0,  "s2_girl.mp3"),
    (13.5, "s3_host.mp3"),
    (15.4, "s3_robot.mp3"),
    (25.0, "s4_girl.mp3"),
    (35.0, "s5a_robot.mp3"),
    (39.6, "s5b_girl.mp3"),
    (42.3, "s5c_robot.mp3"),
    (58.0, "s7a_robot.mp3"),
    (64.6, "s7b_girl.mp3"),
    (68.0, "s8a_girl.mp3"),
    (70.0, "s8b_robot.mp3"),
    (76.0, "s9_robot.mp3"),
]
# speaking intervals per character for lip flap
SPEAK = {
    "girl":  [(6.0,10.0),(25.0,29.5),(39.6,42.3),(64.6,66.5),(68.0,70.0)],
    "robot": [(15.4,21.5),(35.0,39.6),(42.3,48.6),(58.0,64.6),(70.0,75.5),(76.0,82.5)],
}
ENV = {f: envelope(os.path.join(AUDIO, f)) for _, f in SCHED}

def speak_open(char, t):
    for a, b in SPEAK[char]:
        if a <= t <= b:
            clip = None
            for st, cf in SCHED:
                if abs(st - a) < 0.05:
                    clip = cf
            if clip:
                e = ENV[clip]
                i = min(len(e)-1, int((t-a)*FPS))
                return 0.25 + 0.75*e[i]
    return 0.0

def blink_phase(t, period=4.2, dur=0.16):
    p = (t % period)
    return p < dur

def ease(x): return x*x*(3-2*x)

# ---------- scenes ----------
def scene1(c, t):
    d = ImageDraw.Draw(c, "RGBA")
    f1 = font(120); f2 = font(150); f3 = font(60)
    a = min(1.0, t/1.2)
    draw_shadow_text(d, ((W-d.textlength("I FIRED",font=f1))/2, 560), "I FIRED", f1, (255,255,255,int(255*a)))
    draw_shadow_text(d, ((W-d.textlength("MYSELF",font=f2))/2, 700), "MYSELF", f2, (230,40,40,int(255*min(1,(t-0.4)/1.0))))
    draw_shadow_text(d, ((W-d.textlength("Handled.",font=f3))/2, 900), "Handled.", f3, (180,190,200,int(220*min(1,(t-1.0)/1.0))))
    # mic prop
    d.rounded_rectangle([W/2-6, 1080, W/2+6, 1320], radius=6, fill=(60,64,72,255))
    d.ellipse([W/2-34, 1300, W/2+34, 1380], fill=(40,44,52,255))
    return c

def scene_generic(c, t, draw_fn):
    return draw_fn(c, t)

def draw_confessional(c, t, char, charname, base_h, mood):
    cb = place(c, char, W/2, H*0.92, base_h * (1+0.012*math.sin(t*1.6)))
    op = speak_open(charname, t)
    mouth(c, cb, op, robot=(charname=="robot"))
    if charname == "robot":
        robot_blink(c, cb, blink_phase(t))
    return cb

def build_frame(t, bg, girl_awake, girl_asleep, robot_s, robot_t):
    c = bg.copy()
    if t < 6.0:
        return scene1(c, t)
    # SCENE 2: girl confessional
    if 6.0 <= t < 13.5:
        ent = ease(min(1,(t-6.0)/0.8))
        cb = place(c, girl_awake, W/2, H*0.93, 1180*ent)
        op = speak_open("girl", t)
        mouth(c, cb, op)
        draw_caption(c, "I fired myself from my own business.", min(1,(t-6.4)/0.5))
        return c
    # SCENE 3: robot confessional (host VO)
    if 13.5 <= t < 24.0:
        ent = ease(min(1,(t-13.5)/0.8))
        cb = place(c, robot_s, W/2, H*0.90, 720*ent)
        robot_blink(c, cb, blink_phase(t))
        op = speak_open("robot", t)
        mouth(c, cb, op, robot=True)
        # host indicator
        d = ImageDraw.Draw(c,"RGBA")
        if t < 15.4:
            f=font(40); draw_shadow_text(d,((W-d.textlength("HOST (off-screen)",font=f))/2, H-360),"HOST (off-screen)",f,(200,210,220,220))
        draw_caption(c, "She replied to clients at midnight. In pajamas.", min(1,(t-15.8)/0.6))
        return c
    # SCENE 4: bed flashback
    if 24.0 <= t < 35.0:
        lt = t-24.0
        # orange blanket bed (lower area)
        d = ImageDraw.Draw(c,"RGBA")
        d.rectangle([0, H*0.55, W, H], fill=(214,120,52,255))
        d.rectangle([0, H*0.55, W, H*0.60], fill=(232,150,80,255))
        # pillow
        d.ellipse([W*0.18, H*0.50, W*0.62, H*0.66], fill=(240,238,232,255))
        # girl asleep -> wakes
        woke = lt > 4.0
        g = girl_awake if woke else girl_asleep
        cb = place(c, g, W*0.40, H*0.66, 560)
        if woke:
            op = speak_open("girl", t); mouth(c, cb, op)
            # light beam on face
            d = ImageDraw.Draw(c,"RGBA")
            d.polygon([(W*0.40, H*0.40),(W*0.10,H*0.10),(W*0.70,H*0.10)], fill=(255,250,230,40))
            draw_caption(c, "Reply now, or lose the booking.", min(1,(lt-4.2)/0.5))
        else:
            # stamp
            f=font(34); draw_shadow_text(d,((W-d.textlength("LAST NIGHT  11:47 PM",font=f))/2, H*0.30),"LAST NIGHT  11:47 PM",f,(255,120,120,230))
            # phone buzzing with messages
            px, py = W*0.66, H*0.40
            d.rounded_rectangle([px, py, px+150, py+300], radius=24, fill=(20,22,28,255))
            d.rounded_rectangle([px+10, py+10, px+140, py+70], radius=14, fill=(40,44,54,255))
            msgs = ["Price?", "Slots tomorrow?", "Hello??"]
            for i,mm in enumerate(msgs):
                if lt > 1.0 + i*1.1:
                    bx = px+160; by = py+20+i*70
                    f2=font(30)
                    bw = d.textlength(mm,font=f2)+30
                    d.rounded_rectangle([bx, by, bx+bw, by+56], radius=16, fill=(70,120,200,255))
                    draw_shadow_text(d,(bx+15,by+8),mm,f2,(255,255,255,255))
        return c
    # SCENE 5: robot walks in
    if 35.0 <= t < 49.0:
        lt = t-35.0
        # girl on right
        cb_g = place(c, girl_awake, W*0.72, H*0.93, 1100)
        gop = speak_open("girl", t); mouth(c, cb_g, gop)
        # robot enters from left
        ent = ease(min(1, lt/2.2))
        rx = W*0.30 + (W*0.30)*ent
        swing = 18*math.sin(lt*7) * ent
        cb_r = place(c, robot_s, rx, H*0.90 + swing, 700)
        robot_blink(c, cb_r, blink_phase(t))
        rop = speak_open("robot", t); mouth(c, cb_r, rop, robot=True)
        cap = ""
        if 35.0 <= t < 39.6: cap = "Then stop replying. That's my job."
        elif 39.6 <= t < 42.3: cap = "You'd answer my clients? At 2 a.m.?"
        else: cap = "Girl, sleep. Tomorrow's brain, not midnight."
        draw_caption(c, cap, 1.0)
        return c
    # SCENE 6: robot works, girl sleeps
    if 49.0 <= t < 58.0:
        lt = t-49.0
        # bed
        d = ImageDraw.Draw(c,"RGBA")
        d.rectangle([0, H*0.60, W, H], fill=(214,120,52,255))
        cb_g = place(c, girl_asleep, W*0.30, H*0.72, 520)
        # laptop
        lx, ly = W*0.62, H*0.72
        d.rounded_rectangle([lx, ly, lx+260, ly+160], radius=14, fill=(30,34,42,255))
        d.rounded_rectangle([lx+20, ly-120, lx+240, ly-10], radius=10, fill=(70,90,120,255))
        cb_r = place(c, robot_s, W*0.70, H*0.78, 560)
        robot_blink(c, cb_r, blink_phase(t))
        # pop ticks
        pops = [("Booked", 1.5), ("Reminder", 3.5), ("Follow-up", 5.5), ("Lead", 7.0)]
        f=font(34)
        for txt, tt in pops:
            if lt > tt and lt < tt+1.6:
                a = int(255*min(1,(lt-tt)/0.3))
                draw_shadow_text(d, (lx+300, ly-110+ (tt*20)%200), "✓ "+txt, f, (120,230,160,a))
        if lt > 0.4:
            draw_caption(c, "While you sleep.", min(1,(lt-0.4)/0.6))
        return c
    # SCENE 7: morning reveal
    if 58.0 <= t < 68.0:
        cb_r = place(c, robot_t, W*0.40, H*0.90, 760)
        robot_blink(c, cb_r, blink_phase(t))
        rop = speak_open("robot", t); mouth(c, cb_r, rop, robot=True)
        # girl amazed (wide-eye overlay)
        cb_g = place(c, girl_awake, W*0.74, H*0.93, 1080)
        gop = speak_open("girl", t); mouth(c, cb_g, gop)
        d = ImageDraw.Draw(c,"RGBA")
        # wide eyes (amazed)
        ex, ey, ew, eh = cb_g
        for sx in (ex+ew*0.40, ex+ew*0.60):
            d.ellipse([sx-28, ey+eh*0.13, sx+28, ey+eh*0.13+56], fill=(255,255,255,235))
            d.ellipse([sx-13, ey+eh*0.13+16, sx+13, ey+eh*0.13+44], fill=(40,30,35,255))
        if 58.0 <= t < 64.6:
            draw_caption(c, "Three booked. Reminders sent. Zero waiting.", 1.0)
        else:
            draw_caption(c, "All that while I slept?", 1.0)
        return c
    # SCENE 8: tag
    if 68.0 <= t < 76.0:
        cb_g = place(c, girl_awake, W*0.66, H*0.93, 1120)
        gop = speak_open("girl", t); mouth(c, cb_g, gop)
        cb_r = place(c, robot_s, W*0.33, H*0.90, 720)
        robot_blink(c, cb_r, blink_phase(t))
        rop = speak_open("robot", t); mouth(c, cb_r, rop, robot=True)
        cap = "Best decision I ever made." if t < 70.0 else "She slept. I booked three. We are not the same."
        draw_caption(c, cap, 1.0)
        return c
    # SCENE 9: CTA
    if t >= 76.0:
        lt = t-76.0
        ent = ease(min(1, lt/0.7))
        cb_r = place(c, robot_s, W*0.5, H*0.90, 820*ent)
        robot_blink(c, cb_r, blink_phase(t, period=3.0))
        rop = speak_open("robot", t); mouth(c, cb_r, rop, robot=True)
        # cursor pointer
        d = ImageDraw.Draw(c,"RGBA")
        d.polygon([(W*0.80, H*0.30),(W*0.80, H*0.42),(W*0.86, H*0.36)], fill=(255,255,255,230))
        draw_caption(c, "Comment MESS — free fix-plan.", 1.0)
        # logo bug
        f=font(34); draw_shadow_text(d,((W-d.textlength("Clause & Code",font=f))/2, H-150),"Clause & Code",f,(160,220,220,230))
        return c

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["audio","video","all"], default="all")
    args = ap.parse_args()
    girl_awake = key_cutout(os.path.join(PROD,"girl_awake_magenta.png"))
    girl_asleep = key_cutout(os.path.join(PROD,"girl_asleep_magenta.png"))
    robot_s = key_cutout(os.path.join(PROD,"robot_sassy_green.png"))
    robot_t = key_cutout(os.path.join(PROD,"robot_tablet_green.png"))
    bg = make_bg()
    if args.mode in ("audio","all"):
        mix_audio()
    if args.mode in ("video","all"):
        render_video(bg, girl_awake, girl_asleep, robot_s, robot_t)

def mix_audio():
    cmd = ["ffmpeg", "-y"]
    for _, f in SCHED:
        cmd += ["-i", os.path.join(AUDIO, f)]
    parts = []
    for i, (st, f) in enumerate(SCHED):
        ms = int(st*1000)
        parts.append(f"[{i}]aresample=44100,adelay={ms}|{ms}[a{i}]")
    ins = "".join(f"[a{i}]" for i in range(len(SCHED)))
    parts.append(f"{ins}amix=inputs={len(SCHED)}:duration=longest:normalize=0[a];[a]volume=0.95,atrim=0:{DURATION},apad=whole_dur={DURATION}[aout]")
    cmd += ["-filter_complex", ";".join(parts), "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", "/tmp/mixed.m4a"]
    subprocess.run(cmd, check=True)
    print("audio mixed -> /tmp/mixed.m4a", file=sys.stderr)

def render_video(bg, ga, gs, rs, rt):
    ff = subprocess.Popen(["ffmpeg","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
                           "-c:v","libx264","-pix_fmt","yuv420p","-crf","19","-preset","medium","/tmp/video.mp4"],
                          stdin=subprocess.PIPE)
    n = int(DURATION*FPS)
    for i in range(n):
        t = i/FPS
        frame = build_frame(t, bg, ga, gs, rs, rt).convert("RGB")
        ff.stdin.write(frame.tobytes())
        if i % 60 == 0:
            print(f"frame {i}/{n}  t={t:.1f}", file=sys.stderr)
    ff.stdin.close()
    ff.wait()
    print("video rendered -> /tmp/video.mp4", file=sys.stderr)
    # mux
    subprocess.run(["ffmpeg","-y","-i","/tmp/video.mp4","-i","/tmp/mixed.m4a","-c:v","copy","-c:a","copy","/home/user/Work/clause-and-code-reel/reel_final.mp4"], check=True)
    print("FINAL -> reel_final.mp4", file=sys.stderr)

if __name__ == "__main__":
    main()
