import math

NAME = "Platypush II"

R_W = 0.078       # wheel radius
HALF = 0.214      # half track
T_W = 8.5         # wheel motor torque
T_B = 26.0        # bill motor torque


def _both(pts):
    return [(x, s * y, z) for s in (-1, 1) for x, y, z in pts]


MESHES = {
    # very shallow sharp lip, coordinates relative to the bill hinge
    "lip": _both([(0.151, 0.296, -0.0548), (0.0, 0.296, -0.0505), (0.0, 0.296, -0.0430)]),
    # steeper ramp behind the lip
    "ramp": _both([(0.087, 0.294, -0.0512), (0.0, 0.294, -0.0470), (0.0, 0.294, -0.0050)]),
    # fixed pushing face above the bill
    "mask": _both([(0.163, 0.294, 0.057), (0.150, 0.294, 0.057),
                   (0.118, 0.285, 0.148), (0.105, 0.285, 0.148)]),
    # body, kept lower than the wheel tops so it can drive upside down
    "hull": _both([(-0.250, 0.110, 0.045), (-0.220, 0.120, 0.030), (-0.200, 0.120, 0.140),
                   (0.080, 0.125, 0.145), (0.145, 0.130, 0.100), (0.145, 0.130, 0.030)]),
}

_X = []
_X.append("""
<geom name="ballast" type="box" size="0.165 0.130 0.021" pos="-0.070 0 0.031" mass="8.0" rgba="0.04 0.22 0.25 1"/>
<geom name="hullg" type="mesh" mesh="hull" mass="0.65" rgba="0.05 0.45 0.48 1"/>
<geom name="maskg" type="mesh" mesh="mask" mass="0.35" rgba="0.07 0.58 0.60 1"/>

<geom type="ellipsoid" size="0.170 0.165 0.065" pos="-0.055 0 0.120" rgba="0.07 0.58 0.60 1" cosmetic="1"/>
<geom type="ellipsoid" size="0.075 0.125 0.050" pos="0.040 0 0.150" rgba="0.10 0.70 0.70 1" cosmetic="1"/>
<geom type="sphere" size="0.034" pos="0.070 0.066 0.192" rgba="1 1 1 1" cosmetic="1"/>
<geom type="sphere" size="0.034" pos="0.070 -0.066 0.192" rgba="1 1 1 1" cosmetic="1"/>
<geom type="sphere" size="0.017" pos="0.094 0.061 0.194" rgba="0.03 0.03 0.05 1" cosmetic="1"/>
<geom type="sphere" size="0.017" pos="0.094 -0.061 0.194" rgba="0.03 0.03 0.05 1" cosmetic="1"/>
<geom type="box" size="0.010 0.034 0.005" pos="0.086 0.066 0.226" euler="0.45 0 0" rgba="0.03 0.15 0.18 1" cosmetic="1"/>
<geom type="box" size="0.010 0.034 0.005" pos="0.086 -0.066 0.226" euler="-0.45 0 0" rgba="0.03 0.15 0.18 1" cosmetic="1"/>
<geom type="cylinder" size="0.043 0.005" pos="0.072 -0.066 0.192" euler="0 1.5708 0" rgba="1.0 0.80 0.15 1" cosmetic="1"/>
<geom type="capsule" size="0.003" fromto="0.070 -0.106 0.187 -0.010 -0.150 0.130" rgba="1.0 0.80 0.15 1" cosmetic="1"/>
<geom type="cylinder" size="0.092 0.006" pos="-0.050 0 0.196" rgba="0.06 0.05 0.09 1" cosmetic="1"/>
<geom type="cylinder" size="0.058 0.060" pos="-0.050 0 0.260" rgba="0.06 0.05 0.09 1" cosmetic="1"/>
<geom type="cylinder" size="0.060 0.012" pos="-0.050 0 0.214" rgba="0.90 0.10 0.30 1" cosmetic="1"/>
<geom type="ellipsoid" size="0.010 0.020 0.055" pos="-0.050 -0.066 0.255" rgba="1.0 0.80 0.15 1" cosmetic="1"/>
<geom type="ellipsoid" size="0.050 0.100 0.014" pos="-0.245 0 0.110" rgba="0.95 0.50 0.08 1" cosmetic="1"/>
<geom type="box" size="0.003 0.075 0.003" pos="-0.262 0 0.123" rgba="0.55 0.25 0.04 1" cosmetic="1"/>
<geom type="box" size="0.003 0.085 0.003" pos="-0.240 0 0.125" rgba="0.55 0.25 0.04 1" cosmetic="1"/>
<geom type="box" size="0.032 0.003 0.003" pos="-0.248 0.035 0.123" rgba="0.55 0.25 0.04 1" cosmetic="1"/>
<geom type="box" size="0.032 0.003 0.003" pos="-0.248 -0.035 0.123" rgba="0.55 0.25 0.04 1" cosmetic="1"/>
""")

for _n, _px, _s in (("fl", 0.060, 1), ("fr", 0.060, -1), ("rl", -0.145, 1), ("rr", -0.145, -1)):
    _X.append(
        '<body name="w%s" pos="%.4f %.4f 0.0782">'
        '<joint name="%s" axis="0 1 0" damping="0.008"/>'
        '<geom type="sphere" size="%.4f" mass="0.62" material="rubber" rgba="0.12 0.10 0.16 1"/>'
        '<geom type="cylinder" size="0.036 0.003" pos="0 %.4f 0" euler="1.5708 0 0" rgba="1.0 0.60 0.10 1" cosmetic="1"/>'
        '<geom type="box" size="0.030 0.002 0.006" pos="0 %.4f 0" rgba="0.05 0.45 0.48 1" cosmetic="1"/>'
        '<geom type="box" size="0.006 0.002 0.030" pos="0 %.4f 0" rgba="0.05 0.45 0.48 1" cosmetic="1"/>'
        '</body>'
        % (_n, _px, _s * HALF, _n, R_W, _s * 0.070, _s * 0.074, _s * 0.074)
    )

_X.append("""
<body name="bill" pos="0.148 0 0.055">
  <joint name="bill" axis="0 1 0" range="-0.95 0.30" damping="0.7"/>
  <geom name="lipg" type="mesh" mesh="lip" mass="0.25" material="steel" rgba="1.0 0.68 0.12 1"/>
  <geom name="rampg" type="mesh" mesh="ramp" mass="0.20" material="steel" rgba="1.0 0.52 0.08 1"/>
  <geom type="ellipsoid" size="0.012 0.008 0.004" pos="0.036 0.040 -0.022" euler="0 0.49 0" rgba="0.35 0.12 0.02 1" cosmetic="1"/>
  <geom type="ellipsoid" size="0.012 0.008 0.004" pos="0.036 -0.040 -0.022" euler="0 0.49 0" rgba="0.35 0.12 0.02 1" cosmetic="1"/>
  <geom type="box" size="0.040 0.010 0.001" pos="0.043 0.200 -0.0265" euler="0 0.488 0" rgba="0.90 0.10 0.30 1" cosmetic="1"/>
  <geom type="box" size="0.040 0.010 0.001" pos="0.043 -0.200 -0.0265" euler="0 0.488 0" rgba="0.90 0.10 0.30 1" cosmetic="1"/>
</body>
""")

XML = "\n".join(_X)

MOTORS = [
    {"joint": "fl", "torque": T_W},
    {"joint": "fr", "torque": T_W},
    {"joint": "rl", "torque": T_W},
    {"joint": "rr", "torque": T_W},
    {"joint": "bill", "torque": T_B},
]

S = {"lift": -1.0, "esc": -1.0, "esc_ready": 0.0, "ret": False,
     "turn": 1.0, "stall": 0.0, "side": 0.0}


def clip(v, lo=-1.0, hi=1.0):
    return lo if v < lo else hi if v > hi else v


def wrap(a):
    return math.atan2(math.sin(a), math.cos(a))


def control(t, me, foe, arena):
    R = me["R"]
    F = foe["R"]
    x, y, z = [float(q) for q in me["pos"]]
    vx, vy = float(me["vel"][0]), float(me["vel"][1])
    fx, fy, fz = [float(q) for q in foe["pos"]]
    fvx, fvy = float(foe["vel"][0]), float(foe["vel"][1])
    spin = float(me["spin"][2])
    up = float(R[2][2])
    foe_up = float(F[2][2])
    s = 1.0 if up >= 0.0 else -1.0

    yaw = math.atan2(R[1][0], R[0][0])
    c, sn = math.cos(yaw), math.sin(yaw)
    dx, dy = fx - x, fy - y
    d = max(0.001, math.hypot(dx, dy))
    r = math.hypot(x, y)
    fwd = vx * c + vy * sn
    along = x * c + y * sn
    across = -x * sn + y * c
    lateral = -vx * sn + vy * c
    bearing = wrap(math.atan2(dy, dx) - yaw)
    ahead = math.cos(bearing)
    radial = (x * vx + y * vy) / max(0.03, r)

    # ---------- table ----------
    rad = float(arena["radius"])
    nr = arena["next_radius"]
    si = arena["shrinks_in"]
    eff = rad
    if nr is not None and si is not None and 0.0 < nr < rad:
        eff = min(rad, float(nr) + 1.25 * max(0.0, float(si) - 0.4))
    safe = max(0.18, eff - 0.28)
    ac = across + 0.12 * lateral
    chord = math.sqrt(max(0.0, safe * safe - ac * ac))
    room_f = max(0.0, chord - along)
    room_b = max(0.0, chord + along)
    vf = min(3.9, math.sqrt(0.16 + 14.0 * room_f) - 0.4)
    vb = min(3.9, math.sqrt(0.16 + 14.0 * room_b) - 0.4)

    # ---------- who is under whom ----------
    slope = (float(F[0][2]) * dx + float(F[1][2]) * dy) / (d * max(0.45, foe_up))
    foe_edge = fz + 0.23 * clip(slope, -0.7, 0.7)
    our_edge = z + 0.25 * float(R[2][0])
    engaged = d < 0.60 and ahead > 0.78
    foe_gone = fz < -0.07

    if engaged and up > 0.8 and our_edge < 0.022 and not foe_gone:
        if (d < 0.50 or (foe_edge > 0.020 and d < 0.55)
                or (fz > 0.022 and d < 0.56)
                or (foe_up < 0.65 and d < 0.50)):
            S["lift"] = t + 0.16
    if d > 0.62 or ahead < 0.55 or foe_gone:
        S["lift"] = -1.0

    if (engaged and t > 0.3 and t >= S["esc_ready"] and up > 0.58
            and foe_up > 0.75 and our_edge > 0.052 and foe_edge < 0.018
            and room_b > 0.42 and r < safe and t < 48.0):
        S["esc"] = t + 0.22
        S["esc_ready"] = t + 0.95
        S["lift"] = -1.0
    escaping = t < S["esc"]
    lifting = t < S["lift"] and not escaping

    # ---------- mode ----------
    if r > safe + 0.04 or (r > safe - 0.04 and radial > 0.8):
        S["ret"] = True
    elif r < max(0.07, safe - 0.13):
        S["ret"] = False
    center = S["ret"] or t > 48.3 or foe_gone

    # ---------- attack ----------
    lead = clip((d - 0.48) * 0.19, 0.0, 0.24)
    ax = dx + lead * (fvx - 0.4 * vx)
    ay = dy + lead * (fvy - 0.4 * vy)
    aim = wrap(math.atan2(ay, ax) - yaw)
    err = wrap(bearing + clip(wrap(aim - bearing), -0.38, 0.38))
    los = (dx * (fvy - vy) - dy * (fvx - vx)) / max(0.12, d * d)
    feed = clip(0.6 * los, -2.6, 2.6)

    if abs(err) < 2.85:
        if abs(err) > 0.05:
            S["turn"] = 1.0 if err > 0.0 else -1.0
    else:
        err = S["turn"] * abs(err)

    wanted = 3.9 * clip((math.cos(err) - 0.28) / 0.72, 0.0, 1.0)
    if engaged and ahead > 0.88:
        wanted = 3.9

    # shoving match going nowhere: work the lip in with a small wiggle
    if engaged and abs(fwd) < 0.15 and t > 0.4:
        S["stall"] += 0.01
    else:
        S["stall"] = 0.0
    if S["stall"] > 0.5 and not center:
        err += 0.16 * math.sin(9.0 * t)

    if escaping:
        wanted = -3.0
        err = bearing
        feed = 0.0

    if center:
        if engaged and not foe_gone and ahead > 0.86 and along < -0.03:
            # the foe stands between me and the middle: go through it
            err = bearing
            feed = 0.35 * clip(los, -3.0, 3.0)
            wanted = 3.9 if S["ret"] else min(3.9, max(0.9, 5.0 * r))
        elif r < 0.10:
            err = 0.0 if foe_gone else bearing
            feed = 0.0
            wanted = clip(-5.0 * along, -0.55, 0.55)
        else:
            e = wrap(math.atan2(-y - 0.14 * vy, -x - 0.14 * vx) - yaw)
            sgn = 1.0
            if abs(e) > 0.5 * math.pi:
                sgn = -1.0
                e = wrap(e + math.pi)
            err = e
            feed = 0.0
            wanted = sgn * min(3.4, 5.0 * r, math.sqrt(12.0 * r)) * max(0.0, math.cos(e))

    wanted = clip(wanted, -max(0.0, vb), max(0.0, vf))

    # ---------- wheels ----------
    wdes = clip(9.4 * err + feed, -6.5, 6.5)
    turn = clip(0.245 * (wdes - spin) + 0.155 * clip(err / 0.16))
    if abs(fwd) > 1.2 and wanted * fwd < 0.0:
        turn = clip(turn, -0.45, 0.45)
    drive = clip(1.4 * (wanted - fwd)) * (1.0 - abs(turn))

    J = me["joints"]
    need = 6.0 if engaged else 4.0
    out = []
    for name, side in (("fl", 1.0), ("fr", -1.0), ("rl", 1.0), ("rr", -1.0)):
        k = side * s
        q = clip(drive - turn * k)
        g = fwd - spin * k * HALF
        w = s * float(J[name][1])
        sg = 1.0 if q >= 0.0 else -1.0
        fade = max(0.12, 1.0 - sg * w / 50.0)
        cmd = q * need / (T_W * fade) + 0.02 * ((g + 0.9 * q) / R_W - w)
        out.append(clip(s * clip(cmd)))

    # ---------- bill (positive = lip down) ----------
    ang = float(J["bill"][0])
    rate = float(J["bill"][1])
    if s < 0.0:
        b = -0.12                      # upside down: the floor is the other way
    elif lifting:
        pitch = math.asin(clip(float(R[2][0])))
        target = clip(pitch - 0.335, -0.43, -0.16)
        b = clip(2.0 * (target - ang) - 0.004 * rate, -1.0, 0.12)
    elif escaping:
        b = 0.05
    else:
        b = 0.06
        if d < 0.95 and ahead > 0.6:
            b = 0.12
        if ang > 0.12:
            b *= 0.5
        if our_edge > 0.05:
            b = min(b, 0.04)

    # ---------- stuck on an edge: thrash until we topple ----------
    if abs(up) < 0.3:
        S["side"] += 0.01
    else:
        S["side"] = 0.0
    if S["side"] > 0.3:
        rock = 1.0 if math.sin(14.0 * t) >= 0.0 else -1.0
        out = [rock, rock, rock, rock]
        b = -0.8 * rock

    out.append(clip(b))
    return [float(q) for q in out]
