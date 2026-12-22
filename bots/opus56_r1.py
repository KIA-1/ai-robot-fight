import math

NAME = "Sir Platypush"

# The whole machine is mirror-symmetric about z = 0.06, so it fights equally well upside down.
XML = """
<geom name="hull" type="box" size="0.15 0.195 0.048" pos="-0.13 0 0.06" mass="7.9" rgba="0.05 0.45 0.48 1"/>
<geom name="rump" type="box" size="0.008 0.28 0.049" pos="-0.28 0 0.06" mass="0.3" rgba="0.95 0.50 0.08 1"/>

<geom type="ellipsoid" size="0.15 0.18 0.06" pos="-0.13 0 0.11" rgba="0.07 0.58 0.60 1" cosmetic="1"/>
<geom type="ellipsoid" size="0.075 0.12 0.055" pos="-0.05 0 0.14" rgba="0.10 0.68 0.68 1" cosmetic="1"/>
<geom type="sphere" size="0.034" pos="0.0 0.065 0.185" rgba="1 1 1 1" cosmetic="1"/>
<geom type="sphere" size="0.034" pos="0.0 -0.065 0.185" rgba="1 1 1 1" cosmetic="1"/>
<geom type="sphere" size="0.017" pos="0.024 0.060 0.187" rgba="0.03 0.03 0.05 1" cosmetic="1"/>
<geom type="sphere" size="0.017" pos="0.024 -0.060 0.187" rgba="0.03 0.03 0.05 1" cosmetic="1"/>
<geom type="cylinder" size="0.043 0.005" pos="0.0 -0.065 0.185" euler="0 1.5708 0" rgba="1.0 0.80 0.15 1" cosmetic="1"/>
<geom type="capsule" size="0.003" fromto="0.0 -0.105 0.18 -0.06 -0.15 0.11" rgba="1.0 0.80 0.15 1" cosmetic="1"/>
<geom type="cylinder" size="0.090 0.006" pos="-0.085 0 0.205" rgba="0.06 0.05 0.09 1" cosmetic="1"/>
<geom type="cylinder" size="0.058 0.060" pos="-0.085 0 0.27" rgba="0.06 0.05 0.09 1" cosmetic="1"/>
<geom type="cylinder" size="0.060 0.012" pos="-0.085 0 0.224" rgba="0.90 0.10 0.30 1" cosmetic="1"/>
<geom type="ellipsoid" size="0.014 0.080 0.110" pos="-0.262 0 0.20" rgba="0.95 0.50 0.08 1" cosmetic="1"/>
<geom type="box" size="0.016 0.050 0.004" pos="-0.262 0 0.19" rgba="0.55 0.25 0.04 1" cosmetic="1"/>
<geom type="box" size="0.016 0.050 0.004" pos="-0.262 0 0.22" rgba="0.55 0.25 0.04 1" cosmetic="1"/>
<geom type="box" size="0.016 0.040 0.004" pos="-0.262 0 0.25" rgba="0.55 0.25 0.04 1" cosmetic="1"/>

<body name="bill" pos="0 0 0.06">
  <joint name="flap" axis="0 -1 0" range="-1.25 1.25" damping="0.05"/>
  <geom name="bill_root" type="mesh" mesh="root" mass="0.7" rgba="1.0 0.55 0.10 1"/>
  <geom name="bill_tip" type="mesh" mesh="tip" mass="0.9" rgba="1.0 0.68 0.12 1"/>
  <geom type="ellipsoid" size="0.014 0.008 0.005" pos="0.12 0.035 0.022" rgba="0.35 0.12 0.02 1" cosmetic="1"/>
  <geom type="ellipsoid" size="0.014 0.008 0.005" pos="0.12 -0.035 0.022" rgba="0.35 0.12 0.02 1" cosmetic="1"/>
</body>

<body name="wfl" pos="0.10 0.245 0.06">
  <joint name="fl" axis="0 1 0" damping="0.003"/>
  <geom type="cylinder" size="0.06 0.035" euler="1.5708 0 0" mass="0.5" material="rubber" rgba="0.12 0.10 0.16 1"/>
  <geom type="box" size="0.048 0.037 0.008" rgba="1.0 0.68 0.12 1" cosmetic="1"/>
  <geom type="box" size="0.008 0.037 0.048" rgba="1.0 0.68 0.12 1" cosmetic="1"/>
</body>
<body name="wfr" pos="0.10 -0.245 0.06">
  <joint name="fr" axis="0 1 0" damping="0.003"/>
  <geom type="cylinder" size="0.06 0.035" euler="1.5708 0 0" mass="0.5" material="rubber" rgba="0.12 0.10 0.16 1"/>
  <geom type="box" size="0.048 0.037 0.008" rgba="1.0 0.68 0.12 1" cosmetic="1"/>
  <geom type="box" size="0.008 0.037 0.048" rgba="1.0 0.68 0.12 1" cosmetic="1"/>
</body>
<body name="wrl" pos="-0.20 0.245 0.06">
  <joint name="rl" axis="0 1 0" damping="0.003"/>
  <geom type="cylinder" size="0.06 0.035" euler="1.5708 0 0" mass="0.5" material="rubber" rgba="0.12 0.10 0.16 1"/>
  <geom type="box" size="0.048 0.037 0.008" rgba="1.0 0.68 0.12 1" cosmetic="1"/>
  <geom type="box" size="0.008 0.037 0.048" rgba="1.0 0.68 0.12 1" cosmetic="1"/>
</body>
<body name="wrr" pos="-0.20 -0.245 0.06">
  <joint name="rr" axis="0 1 0" damping="0.003"/>
  <geom type="cylinder" size="0.06 0.035" euler="1.5708 0 0" mass="0.5" material="rubber" rgba="0.12 0.10 0.16 1"/>
  <geom type="box" size="0.048 0.037 0.008" rgba="1.0 0.68 0.12 1" cosmetic="1"/>
  <geom type="box" size="0.008 0.037 0.048" rgba="1.0 0.68 0.12 1" cosmetic="1"/>
</body>
"""

MESHES = {
    "root": [(-0.01, -0.195, -0.03), (-0.01, 0.195, -0.03),
             (-0.01, -0.195, 0.03), (-0.01, 0.195, 0.03),
             (0.172, -0.195, -0.018), (0.172, 0.195, -0.018),
             (0.172, -0.195, 0.018), (0.172, 0.195, 0.018)],
    "tip": [(0.168, -0.28, -0.018), (0.168, 0.28, -0.018),
            (0.168, -0.28, 0.018), (0.168, 0.28, 0.018),
            (0.297, -0.275, 0.0), (0.297, 0.275, 0.0)],
}

MOTORS = [
    {"joint": "fl", "torque": 6.0},
    {"joint": "fr", "torque": 6.0},
    {"joint": "rl", "torque": 6.0},
    {"joint": "rr", "torque": 6.0},
    {"joint": "flap", "torque": 35.0},
]

S = {"up": False, "t0": -9.0, "tdown": -9.0, "stall": 0.0, "side": 0.0}

WHEEL_R = 0.06
HALF_TRACK = 0.245


def clip(v, lo, hi):
    return lo if v < lo else hi if v > hi else v


def wrap(a):
    return math.atan2(math.sin(a), math.cos(a))


def control(t, me, foe, arena):
    R = me["R"]
    s = 1.0 if R[2][2] >= 0 else -1.0
    x, y = float(me["pos"][0]), float(me["pos"][1])
    yaw = math.atan2(R[1][0], R[0][0])
    hx, hy = math.cos(yaw), math.sin(yaw)

    # usable table radius, looking ahead to the next shrink
    rad = float(arena["radius"])
    nr = arena["next_radius"]
    si = arena["shrinks_in"]
    if nr is not None and si is not None and si < 1.5 and nr > 0.3:
        rad = min(rad, float(nr))

    # foe in my frame
    gx, gy, gz = float(foe["pos"][0]), float(foe["pos"][1]), float(foe["pos"][2])
    dx, dy = gx - x, gy - y
    dist = math.hypot(dx, dy)
    fx = dx * hx + dy * hy
    fy = -dx * hy + dy * hx
    rvx = float(foe["vel"][0]) - float(me["vel"][0])
    rvy = float(foe["vel"][1]) - float(me["vel"][1])
    closing = rvx * hx + rvy * hy

    # ---------- driving ----------
    lead = min(0.2, 0.02 + 0.1 * dist)
    tx = dx + lead * float(foe["vel"][0])
    ty = dy + lead * float(foe["vel"][1])
    e = wrap(math.atan2(ty, tx) - yaw)
    v = 2.8 * max(0.0, math.cos(e)) ** 3
    w = clip(8.0 * e, -9.0, 9.0)

    if dist < 0.2:            # foe is sitting on me: slide out from under it
        v, w = -1.5, 0.0

    r = math.hypot(x, y)
    ox, oy = (x / r, y / r) if r > 1e-6 else (1.0, 0.0)
    c = hx * ox + hy * oy
    margin = rad - 0.17 - r

    foe_gone = gz < -0.08
    if foe_gone or (margin < -0.02 and abs(c) < 0.5):
        # go home, forwards or backwards, whichever is quicker
        e = wrap(math.atan2(-y, -x) - yaw)
        sp = min(1.5, 3.0 * r)
        if abs(e) > math.pi / 2:
            e = wrap(e + math.pi)
            sp = -sp
        v = sp * max(0.0, math.cos(e))
        w = clip(6.0 * e, -7.0, 7.0) if r > 0.08 else 0.0
    else:
        if margin > 0:
            vlim = math.sqrt(12.0 * margin)
        else:
            vlim = max(-2.0, 5.0 * margin - 0.3)
        if c > 0.1:
            v = min(v, vlim / c)
        elif c < -0.1:
            v = max(v, vlim / c)
        v = clip(v, -2.8, 2.8)

    J = me["joints"]
    out = []
    for name, side in (("fl", 1.0), ("fr", -1.0), ("rl", 1.0), ("rr", -1.0)):
        ground = v - w * s * side * HALF_TRACK
        target = s * clip(ground / WHEEL_R, -48.0, 48.0)
        out.append(clip(0.03 * (target - float(J[name][1])), -1.0, 1.0))

    # ---------- bill ----------
    ang = s * float(J["flap"][0])
    rate = s * float(J["flap"][1])
    fup = float(foe["up"])
    near = fx > 0.0 and abs(fy) < 0.3

    if near and fx < 0.6 and abs(closing) < 0.25:
        S["stall"] += 0.01
    else:
        S["stall"] = 0.0

    if not S["up"]:
        lifted = abs(fup) < 0.985 or (fup > 0 and gz > 0.02)
        if near and not foe_gone and t - S["tdown"] > 0.3 and t > 0.2:
            if fx < 0.40 or (fx < 0.55 and lifted) or S["stall"] > 0.3:
                S["up"] = True
                S["t0"] = t
                S["stall"] = 0.0
    else:
        age = t - S["t0"]
        if age > 0.7 or (age > 0.15 and (fx > 0.75 or fx <= 0.0)):
            S["up"] = False
            S["tdown"] = t
            S["stall"] = 0.0

    if S["up"]:
        if ang < 0.45:
            f = 1.0 if rate < 10.0 else 0.0
        else:
            f = clip(4.0 * (0.85 - ang) - 0.08 * rate, -1.0, 1.0)
    else:
        if ang > -0.1:
            f = clip(0.03 * (-6.0 - rate), -0.3, 0.3)
        else:
            f = -0.05

    # stuck standing on an edge: wave the bill until we topple
    if abs(R[2][2]) < 0.3:
        S["side"] += 0.01
    else:
        S["side"] = 0.0
    if S["side"] > 0.4:
        f = 0.7 * math.sin(9.0 * t)

    out.append(clip(s * f, -1.0, 1.0))
    return [float(q) for q in out]
