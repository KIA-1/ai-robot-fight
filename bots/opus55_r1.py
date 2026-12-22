import math

NAME = "SHOVELHEAD"

# Low, wide four-wheel-drive pusher with a floor-hugging, spring-free, motor-pressed steel scoop.
# The chassis and wheels are rubber-on-table for maximum traction. The scoop pivots so its lip always
# rides the table, and the robot still drives (and the scoop still reaches the floor) when upside down.

XML = """
<geom name="chassis" type="box" size="0.195 0.21 0.04" pos="-0.085 0 0.07" mass="8.3" rgba="0.32 0.1 0.45 1"/>
<geom type="box" size="0.17 0.19 0.004" pos="-0.095 0 0.112" rgba="0.15 0.05 0.22 1" cosmetic="1"/>
<geom type="box" size="0.13 0.012 0.025" pos="-0.13 0 0.135" rgba="1 0.45 0 1" cosmetic="1"/>
<geom type="box" size="0.03 0.012 0.018" pos="-0.03 0 0.128" rgba="1 0.45 0 1" cosmetic="1"/>
<geom type="box" size="0.18 0.002 0.01" pos="-0.085 0.212 0.07" rgba="0.6 1 0.1 1" cosmetic="1"/>
<geom type="box" size="0.18 0.002 0.01" pos="-0.085 -0.212 0.07" rgba="0.6 1 0.1 1" cosmetic="1"/>
<geom type="sphere" size="0.032" pos="0.06 0.09 0.12" rgba="1 1 1 1" cosmetic="1"/>
<geom type="sphere" size="0.032" pos="0.06 -0.09 0.12" rgba="1 1 1 1" cosmetic="1"/>
<geom type="sphere" size="0.016" pos="0.087 0.09 0.125" rgba="0 0 0 1" cosmetic="1"/>
<geom type="sphere" size="0.016" pos="0.087 -0.09 0.125" rgba="0 0 0 1" cosmetic="1"/>
<geom type="box" size="0.008 0.035 0.004" pos="0.07 0.09 0.158" euler="0.4 0 0" rgba="0 0 0 1" cosmetic="1"/>
<geom type="box" size="0.008 0.035 0.004" pos="0.07 -0.09 0.158" euler="-0.4 0 0" rgba="0 0 0 1" cosmetic="1"/>
<body name="wfl" pos="0.04 0.25 0.07">
  <joint name="fl" axis="0 1 0"/>
  <geom type="cylinder" size="0.07 0.025" euler="1.5708 0 0" mass="0.6" material="rubber" rgba="0.08 0.08 0.08 1"/>
  <geom type="cylinder" size="0.035 0.027" euler="1.5708 0 0" rgba="0.6 1 0.1 1" cosmetic="1"/>
</body>
<body name="wrl" pos="-0.2 0.25 0.07">
  <joint name="rl" axis="0 1 0"/>
  <geom type="cylinder" size="0.07 0.025" euler="1.5708 0 0" mass="0.6" material="rubber" rgba="0.08 0.08 0.08 1"/>
  <geom type="cylinder" size="0.035 0.027" euler="1.5708 0 0" rgba="0.6 1 0.1 1" cosmetic="1"/>
</body>
<body name="wfr" pos="0.04 -0.25 0.07">
  <joint name="fr" axis="0 1 0"/>
  <geom type="cylinder" size="0.07 0.025" euler="1.5708 0 0" mass="0.6" material="rubber" rgba="0.08 0.08 0.08 1"/>
  <geom type="cylinder" size="0.035 0.027" euler="1.5708 0 0" rgba="0.6 1 0.1 1" cosmetic="1"/>
</body>
<body name="wrr" pos="-0.2 -0.25 0.07">
  <joint name="rr" axis="0 1 0"/>
  <geom type="cylinder" size="0.07 0.025" euler="1.5708 0 0" mass="0.6" material="rubber" rgba="0.08 0.08 0.08 1"/>
  <geom type="cylinder" size="0.035 0.027" euler="1.5708 0 0" rgba="0.6 1 0.1 1" cosmetic="1"/>
</body>
<body name="scoopb" pos="0.12 0 0.08">
  <joint name="scoop" axis="0 1 0" range="-0.75 0.12"/>
  <geom type="mesh" mesh="wedge" mass="1.2" material="steel" rgba="1 0.8 0 1"/>
  <geom type="box" size="0.085 0.022 0.0015" pos="0.088 -0.22 -0.0368" euler="0 0.41 0" rgba="0.05 0.05 0.05 1" cosmetic="1"/>
  <geom type="box" size="0.085 0.022 0.0015" pos="0.088 -0.11 -0.0368" euler="0 0.41 0" rgba="0.05 0.05 0.05 1" cosmetic="1"/>
  <geom type="box" size="0.085 0.022 0.0015" pos="0.088 0 -0.0368" euler="0 0.41 0" rgba="0.05 0.05 0.05 1" cosmetic="1"/>
  <geom type="box" size="0.085 0.022 0.0015" pos="0.088 0.11 -0.0368" euler="0 0.41 0" rgba="0.05 0.05 0.05 1" cosmetic="1"/>
  <geom type="box" size="0.085 0.022 0.0015" pos="0.088 0.22 -0.0368" euler="0 0.41 0" rgba="0.05 0.05 0.05 1" cosmetic="1"/>
</body>
"""

MESHES = {
    "wedge": [
        (0.0, -0.29, 0.0), (0.0, 0.29, 0.0),
        (0.0, -0.29, -0.076), (0.0, 0.29, -0.076),
        (0.175, -0.29, -0.076), (0.175, 0.29, -0.076),
    ]
}

MOTORS = [
    {"joint": "fl", "torque": 14.5},
    {"joint": "rl", "torque": 14.5},
    {"joint": "fr", "torque": 14.5},
    {"joint": "rr", "torque": 14.5},
    {"joint": "scoop", "torque": 2.0},
]


def _wrap(a):
    return (a + math.pi) % (2.0 * math.pi) - math.pi


def _clamp(x, lo, hi):
    return lo if x < lo else (hi if x > hi else x)


def control(t, me, foe, arena):
    R = me["R"]
    fx = float(R[0][0]); fy = float(R[1][0])
    lx = float(R[0][1]); ly = float(R[1][1])
    uz = float(R[2][2])
    s = 1.0 if uz >= 0.0 else -1.0
    # yaw produced by driving the left (+y) wheels forward
    kL = s * (lx * fy - ly * fx)
    if abs(kL) < 0.3:
        kL = -0.3 * s if kL == 0 else math.copysign(0.3, kL)
    h = math.atan2(fy, fx)

    mx, my = float(me["pos"][0]), float(me["pos"][1])
    mvx, mvy = float(me["vel"][0]), float(me["vel"][1])
    ox, oy, oz = float(foe["pos"][0]), float(foe["pos"][1]), float(foe["pos"][2])
    ovx, ovy = float(foe["vel"][0]), float(foe["vel"][1])
    try:
        spin_z = float(me["spin"][2])
    except Exception:
        spin_z = 0.0

    rad = float(arena.get("radius", 1.5))
    nr = arena.get("next_radius", rad)
    if nr is None:
        nr = rad
    si = arena.get("shrinks_in", 99.0)
    if si is None:
        si = 99.0
    reff = min(rad, float(nr)) if float(si) < 1.5 else rad

    dme = math.hypot(mx, my)
    dfoe = math.hypot(ox, oy)
    dx, dy = ox - mx, oy - my
    dist = math.hypot(dx, dy)

    # distance to edge along current motion, and stopping need
    sp = math.hypot(mvx, mvy)
    edge_ahead = 9.0
    if sp > 0.05:
        dxu, dyu = mvx / sp, mvy / sp
        pd = mx * dxu + my * dyu
        disc = pd * pd - (mx * mx + my * my) + reff * reff
        edge_ahead = -pd + math.sqrt(max(disc, 0.0))
    stop_need = sp * sp / 12.0 + 0.15

    foe_out = (oz < -0.05) or (dfoe > reff + 0.05)
    engaged = dist < 0.5

    push = False
    if foe_out:
        tx, ty, spd, rev = 0.0, 0.0, 0.7, True
    elif (not engaged) and (edge_ahead < stop_need or reff - dme < 0.25):
        tx, ty, spd, rev = 0.0, 0.0, 1.0, True
    elif t > 47.0 and dist > 0.6 and dme > 0.1:
        tx, ty, spd, rev = 0.0, 0.0, 0.8, True
    else:
        lead = _clamp(dist / 2.5, 0.0, 0.3)
        px = ox + ovx * lead
        py = oy + ovy * lead
        if dfoe > 1e-3:
            ux, uy = ox / dfoe, oy / dfoe
        else:
            ux, uy = 0.0, 0.0
        k = _clamp((dist - 0.45) * 0.5, 0.0, 0.2)
        tx = px - k * ux
        ty = py - k * uy
        spd, rev = 1.0, False
        push = True

    b = math.atan2(ty - my, tx - mx)
    err = _wrap(b - h)
    direction = 1.0
    if rev and abs(err) > math.pi / 2:
        err = _wrap(err + math.pi)
        direction = -1.0

    if push and engaged and abs(err) < 0.8:
        v = 1.0
        w = 1.5 * err - 0.1 * spin_z + 0.25 * math.sin(2.0 * math.pi * 1.5 * t)
    else:
        v = spd * max(0.0, math.cos(err))
        w = 2.2 * err - 0.1 * spin_z
    w = _clamp(w, -1.0, 1.0)

    base = s * direction * v
    uL = base + w * kL
    uR = base - w * kL
    m = max(1.0, abs(uL), abs(uR))
    uL /= m
    uR /= m
    uL = _clamp(uL, -1.0, 1.0)
    uR = _clamp(uR, -1.0, 1.0)

    return [uL, uL, uR, uR, s]
