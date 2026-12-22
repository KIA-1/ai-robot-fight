import math

NAME = "SHOVELHEAD II"

# A low four-wheel-drive pusher with a full-width steel plate in front. The plate's lip lies on the
# table and its top rises only about 4 degrees. When two wedges meet lip to lip, the one with the
# shallower face ends up underneath. Once the foe is riding the plate, a 26 Nm hinge lifts the plate
# to take the weight off the foe's wheels, and the 4WD pushes it off the table.

XML = """
<geom name="chassis" type="box" size="0.13 0.165 0.03" pos="-0.10 0 0.05" mass="8.4" rgba="0.32 0.10 0.45 1"/>
<geom name="ramp" type="mesh" mesh="ramp" mass="0.5" rgba="1 0.45 0 1"/>
<geom name="tail" type="mesh" mesh="tail" mass="0.3" rgba="1 0.45 0 1"/>
<geom type="box" size="0.09 0.15 0.004" pos="-0.14 0 0.084" rgba="0.15 0.05 0.22 1" cosmetic="1"/>
<geom type="box" size="0.02 0.006 0.026" pos="-0.11 0 0.11" rgba="0.6 1 0.1 1" cosmetic="1"/>
<geom type="box" size="0.02 0.006 0.020" pos="-0.16 0 0.104" rgba="0.6 1 0.1 1" cosmetic="1"/>
<geom type="box" size="0.02 0.006 0.014" pos="-0.21 0 0.098" rgba="0.6 1 0.1 1" cosmetic="1"/>
<geom type="sphere" size="0.03" pos="-0.07 0.09 0.115" rgba="1 1 1 1" cosmetic="1"/>
<geom type="sphere" size="0.03" pos="-0.07 -0.09 0.115" rgba="1 1 1 1" cosmetic="1"/>
<geom type="sphere" size="0.015" pos="-0.045 0.09 0.12" rgba="0 0 0 1" cosmetic="1"/>
<geom type="sphere" size="0.015" pos="-0.045 -0.09 0.12" rgba="0 0 0 1" cosmetic="1"/>
<geom type="box" size="0.008 0.035 0.004" pos="-0.06 0.09 0.15" euler="0.4 0 0" rgba="0 0 0 1" cosmetic="1"/>
<geom type="box" size="0.008 0.035 0.004" pos="-0.06 -0.09 0.15" euler="-0.4 0 0" rgba="0 0 0 1" cosmetic="1"/>
<geom type="box" size="0.12 0.002 0.01" pos="-0.10 0.167 0.05" rgba="0.6 1 0.1 1" cosmetic="1"/>
<geom type="box" size="0.12 0.002 0.01" pos="-0.10 -0.167 0.05" rgba="0.6 1 0.1 1" cosmetic="1"/>
<body name="wfl" pos="0.0 0.24 0.075">
  <joint name="fl" axis="0 1 0" damping="0.005"/>
  <geom type="cylinder" size="0.075 0.028" euler="1.5708 0 0" mass="0.45" material="rubber" rgba="0.08 0.08 0.08 1"/>
  <geom type="cylinder" size="0.04 0.03" euler="1.5708 0 0" rgba="0.6 1 0.1 1" cosmetic="1"/>
</body>
<body name="wrl" pos="-0.2 0.24 0.075">
  <joint name="rl" axis="0 1 0" damping="0.005"/>
  <geom type="cylinder" size="0.075 0.028" euler="1.5708 0 0" mass="0.45" material="rubber" rgba="0.08 0.08 0.08 1"/>
  <geom type="cylinder" size="0.04 0.03" euler="1.5708 0 0" rgba="0.6 1 0.1 1" cosmetic="1"/>
</body>
<body name="wfr" pos="0.0 -0.24 0.075">
  <joint name="fr" axis="0 1 0" damping="0.005"/>
  <geom type="cylinder" size="0.075 0.028" euler="1.5708 0 0" mass="0.45" material="rubber" rgba="0.08 0.08 0.08 1"/>
  <geom type="cylinder" size="0.04 0.03" euler="1.5708 0 0" rgba="0.6 1 0.1 1" cosmetic="1"/>
</body>
<body name="wrr" pos="-0.2 -0.24 0.075">
  <joint name="rr" axis="0 1 0" damping="0.005"/>
  <geom type="cylinder" size="0.075 0.028" euler="1.5708 0 0" mass="0.45" material="rubber" rgba="0.08 0.08 0.08 1"/>
  <geom type="cylinder" size="0.04 0.03" euler="1.5708 0 0" rgba="0.6 1 0.1 1" cosmetic="1"/>
</body>
<body name="plate" pos="0.095 0 0.008">
  <joint name="lift" axis="0 -1 0" range="-0.3 1.1" damping="0.3"/>
  <geom type="mesh" mesh="blade" mass="0.9" material="steel" rgba="1 0.8 0 1"/>
  <geom type="box" size="0.07 0.02 0.001" pos="0.11 0.2 0.0" euler="0 0.068 0" rgba="0.05 0.05 0.05 1" cosmetic="1"/>
  <geom type="box" size="0.07 0.02 0.001" pos="0.11 0.1 0.0" euler="0 0.068 0" rgba="0.05 0.05 0.05 1" cosmetic="1"/>
  <geom type="box" size="0.07 0.02 0.001" pos="0.11 0 0.0" euler="0 0.068 0" rgba="0.05 0.05 0.05 1" cosmetic="1"/>
  <geom type="box" size="0.07 0.02 0.001" pos="0.11 -0.1 0.0" euler="0 0.068 0" rgba="0.05 0.05 0.05 1" cosmetic="1"/>
  <geom type="box" size="0.07 0.02 0.001" pos="0.11 -0.2 0.0" euler="0 0.068 0" rgba="0.05 0.05 0.05 1" cosmetic="1"/>
</body>
"""

MESHES = {
    "blade": [
        (0.205, -0.295, -0.0079), (0.205, 0.295, -0.0079),
        (0.0, -0.295, -0.004), (0.0, 0.295, -0.004),
        (0.0, -0.295, 0.006), (0.0, 0.295, 0.006),
    ],
    "ramp": [
        (0.10, -0.2, 0.012), (0.10, 0.2, 0.012),
        (-0.04, -0.2, 0.012), (-0.04, 0.2, 0.012),
        (-0.04, -0.2, 0.11), (-0.04, 0.2, 0.11),
    ],
    "tail": [
        (-0.22, -0.2, 0.02), (-0.22, 0.2, 0.02),
        (-0.30, -0.2, 0.008), (-0.30, 0.2, 0.008),
        (-0.22, -0.2, 0.085), (-0.22, 0.2, 0.085),
    ],
}

MOTORS = [
    {"joint": "fl", "torque": 8.5},
    {"joint": "rl", "torque": 8.5},
    {"joint": "fr", "torque": 8.5},
    {"joint": "rr", "torque": 8.5},
    {"joint": "lift", "torque": 26.0},
]


def _clip(v, lo=-1.0, hi=1.0):
    if v != v:
        return 0.0
    return lo if v < lo else (hi if v > hi else v)


def _wrap(a):
    return math.atan2(math.sin(a), math.cos(a))


S = {}


def _reset():
    S.update({"last": -1.0, "esc": -1.0, "esc_ready": 0.0, "lift": -1.0,
              "ret": False, "stall": 0.0, "tside": 1.0, "side": 0.0})


_reset()


def control(t, me, foe, arena):
    if t < S["last"]:
        _reset()
    S["last"] = t

    R = me["R"]
    hx = float(R[0][0]); hy = float(R[1][0])
    hn = math.hypot(hx, hy)
    if hn < 1e-6:
        hx, hy = 1.0, 0.0
    else:
        hx /= hn; hy /= hn
    yaw = math.atan2(hy, hx)
    uz = float(R[2][2])
    sg = 1.0 if uz >= 0.0 else -1.0
    pitch = float(R[2][0])

    x = float(me["pos"][0]); y = float(me["pos"][1]); z = float(me["pos"][2])
    vx = float(me["vel"][0]); vy = float(me["vel"][1])
    wz = float(me["spin"][2])
    ox = float(foe["pos"][0]); oy = float(foe["pos"][1]); oz = float(foe["pos"][2])
    ovx = float(foe["vel"][0]); ovy = float(foe["vel"][1])
    fup = float(foe["up"])
    FR = foe["R"]
    ang, rate = me["joints"]["lift"]
    ang = float(ang); rate = float(rate)

    rad = float(arena["radius"])
    nr = arena.get("next_radius")
    si = arena.get("shrinks_in")
    eff = rad
    if nr is not None and si is not None:
        nr = float(nr); si = float(si)
        if 0.0 < nr < rad:
            eff = min(rad, nr + 1.25 * max(0.0, si - 0.4))
    safe = max(0.17, eff - 0.27)

    dx = ox - x; dy = oy - y
    d = max(1e-3, math.hypot(dx, dy))
    ahead = (dx * hx + dy * hy) / d
    cross = (-dx * hy + dy * hx) / d
    bearing = math.atan2(cross, ahead)
    r = math.hypot(x, y)
    speed = math.hypot(vx, vy)
    vf = vx * hx + vy * hy
    vs = -vx * hy + vy * hx
    along = x * hx + y * hy
    across = -x * hy + y * hx
    radial_v = (x * vx + y * vy) / max(0.03, r)
    rfoe = math.hypot(ox, oy)
    los_rate = (dx * (ovy - vy) - dy * (ovx - vx)) / max(0.12, d * d)

    # braking room ahead / behind
    lim = max(0.12, eff - 0.2)
    q = across + 0.12 * vs
    chord = math.sqrt(max(0.0, lim * lim - q * q))
    room_f = max(0.0, chord - along)
    room_r = max(0.0, chord + along)

    def vlim(room):
        return min(3.8, max(0.0, math.sqrt(0.04 + 11.0 * room) - 0.2))

    vmax_f = vlim(room_f)
    vmax_r = vlim(room_r)

    # how lifted is the foe's edge facing us
    fsl = (float(FR[0][2]) * dx + float(FR[1][2]) * dy) / d
    if fup > 0.3:
        foe_edge = oz + 0.22 * _clip(fsl / max(0.45, fup), -0.7, 0.7)
    elif fup < -0.3:
        foe_edge = oz + 0.22 * _clip(-fsl / max(0.45, -fup), -0.7, 0.7)
    else:
        foe_edge = oz + 0.03
    my_edge = z + 0.30 * pitch
    upright = uz > 0.75
    engaged = d < 0.62 and ahead > 0.75
    foe_out = oz < -0.06 or rfoe > rad + 0.12

    # lifting when the foe rides our plate
    winning = (upright and engaged and my_edge < 0.035 and oz > -0.03 and not foe_out
               and (foe_edge > 0.022 or oz > 0.025 or (abs(fup) < 0.7 and d < 0.5)))
    if winning:
        S["lift"] = t + 0.25
    if d > 0.72 or ahead < 0.5 or foe_out or not upright:
        S["lift"] = -1.0
    lifting = t < S["lift"]

    # escape when wedged
    wedged = engaged and (my_edge > 0.045 or (upright and ang > 0.12 and not lifting))
    if (t >= S["esc_ready"] and t > 0.3 and t < 48.3 and uz > 0.55 and wedged
            and foe_edge < 0.02 and room_r > 0.35 and r < safe):
        S["esc"] = t + 0.25
        S["esc_ready"] = t + 0.9
        S["lift"] = -1.0
        lifting = False

    if engaged and not lifting and abs(vf) < 0.12 and t >= S["esc"]:
        S["stall"] += 0.01
    else:
        S["stall"] = 0.0
    if S["stall"] > 1.2 and room_r > 0.4 and r < safe and t < 48.3:
        S["esc"] = t + 0.18
        S["esc_ready"] = t + 0.9
        S["stall"] = 0.0
    escaping = t < S["esc"]

    if r > safe + 0.05 or (r > safe - 0.04 and radial_v > 0.8):
        S["ret"] = True
    elif r < max(0.06, safe - 0.15):
        S["ret"] = False

    center_mode = S["ret"] or t > 48.3 or foe_out
    if center_mode:
        tx = -x - 0.15 * vx
        ty = -y - 0.15 * vy
        ce = _wrap(math.atan2(ty, tx) - yaw)
        dirn = 1.0
        if abs(ce) > 0.5 * math.pi:
            dirn = -1.0
            ce = _wrap(ce + math.pi)
        err = ce
        v_t = dirn * min(3.0, 5.0 * r, math.sqrt(12.0 * r)) * max(0.0, math.cos(ce))
        if r < 0.1:
            err = bearing
            v_t = _clip(-5.0 * along, -0.5, 0.5)
        inward = (-x * dx - y * dy) / (max(r, 1e-3) * d)
        if engaged and inward > 0.3 and not foe_out:
            err = bearing
            v_t = 3.0
    else:
        lead = _clip((d - 0.45) * 0.2, 0.0, 0.25)
        tx = dx + lead * ovx - 0.4 * lead * vx
        ty = dy + lead * ovy - 0.4 * lead * vy
        tb = _wrap(math.atan2(ty, tx) - yaw)
        tb = _wrap(bearing + _clip(_wrap(tb - bearing), -0.4, 0.4))
        err = tb
        if abs(err) < 2.8:
            if abs(err) > 0.05:
                S["tside"] = 1.0 if err > 0 else -1.0
        else:
            err = S["tside"] * abs(err)
        al = _clip((math.cos(err) - 0.3) / 0.7, 0.0, 1.0)
        v_t = 3.7 * al
        if engaged and ahead > 0.88:
            v_t = 3.7

    if escaping:
        err = bearing
        v_t = -2.8

    if v_t >= 0.0:
        v_t = min(v_t, vmax_f)
    else:
        v_t = max(v_t, -vmax_r)

    # emergency braking
    st = 0.06 + speed / 12.0
    sr = math.hypot(x + st * vx, y + st * vy)
    danger = sr > eff - 0.17 and radial_v > 0.25
    if danger:
        if along * vf > 0.0:
            v_t = 0.0
        if r > eff - 0.22:
            if along > 0.04:
                v_t = -min(2.5, vmax_r)
            elif along < -0.04:
                v_t = min(2.5, vmax_f)

    w_t = _clip(9.0 * err + 0.5 * _clip(los_rate, -3.0, 3.0) * (0.0 if center_mode else 1.0), -7.0, 7.0)
    turn = _clip(0.22 * (w_t - wz) + 0.14 * _clip(err / 0.18))
    if danger and abs(vf) > 0.6:
        turn = _clip(turn, -0.3, 0.3)
    thrust = _clip(v_t / 3.75 + 1.3 * (v_t - vf))
    drive = thrust * (1.0 - 0.6 * abs(turn))
    left = drive * sg - turn
    right = drive * sg + turn
    m = max(1.0, abs(left), abs(right))
    left /= m
    right /= m

    # plate
    if abs(uz) < 0.3:
        S["side"] += 0.01
    else:
        S["side"] = 0.0
    if S["side"] > 0.4:
        p = math.sin(10.0 * t)
        rock = 1.0 if math.sin(7.0 * t) >= 0.0 else -1.0
        return [rock, rock, -rock, -rock, _clip(p)]

    if not upright:
        p = -0.1
    elif lifting:
        if ang < 0.3:
            p = 1.0
        else:
            p = _clip(4.0 * (0.7 - ang) - 0.06 * rate)
    elif escaping:
        p = -0.45
    else:
        press = 0.3 if (d < 0.9 and ahead > 0.6) else 0.1
        if ang > 0.06:
            p = _clip(-2.5 * ang - 0.04 * rate, -0.8, -press)
        else:
            p = -press

    return [_clip(left), _clip(left), _clip(right), _clip(right), _clip(p)]
