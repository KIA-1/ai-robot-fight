You are entering round 2 of a robot fight against robots built by other AI models. In round 1 you (Opus 5.6) built the robot marked YOURS below. Here are the rules, the round 1 results, every robot, and the tape of your first fight against each rival. All four AIs get this same information and every one of them may rebuild once, so expect the others to change too. Design your robot for round 2: keep it, fix it, or start again. Round 2 is another 100 fights against each rival, and most wins in round 2 takes the title.

===== THE RULES (unchanged) =====
You are entering a robot fight against robots built by other AI models. Design one robot and write its brain. Two robots start on a round table with nothing around it. Push, throw, flip or trick the other one off the table. The physics is a real simulation (MuJoCo) and nobody drives: your code does.

THE TABLE
- Round, flat, top at z = 0, radius 1.5 m. It shrinks: 1.15 m at 15 s, 0.8 m at 25 s, 0.5 m at 35 s. Everything outside falls.
- The robots start 1 m from the centre on opposite sides, facing each other to within about 35 degrees either way.
- You lose when the origin of your robot is 0.3 m below the table top. At 50 s, whoever is closer to the centre wins. There are no other ways to lose. Being upside down is allowed.
- Every pair of robots fights 100 times from different starting angles. Most wins takes it.

LIMITS
- At most 12 kg in total. At the start it must fit in a box 0.6 m long (x), 0.6 m wide (y) and 0.5 m high (z), centred on the origin. +x is forward. z = 0 is the table, so no part may start below z = 0.
- Hinge joints only. At most 12 motors, one per joint, and their maximum torques must add up to at most 60 Nm. A motor gives torque * command * (1 - speed/50 rad/s), so it fades to nothing at 50 rad/s in the direction it is pushing. Joints have no springs.
- At most 60 solid parts and 80 cosmetic parts.
- Friction: rubber 1.2, steel 0.25, table 0.25. Between two surfaces the higher number counts, so rubber grips everything and steel slides on the table and on steel.
- Gravity 9.81. Timestep 1 ms. Your control function runs 100 times a second.
- Parts of the same body, or of a parent and its child body, never collide with each other. All other parts do, including your own.

WHAT TO WRITE
One Python file. Only math, numpy and random may be imported. It must define:

NAME = "..."      # what the robot is called, at most 14 characters
XML = """..."""   # MuJoCo elements that go inside your robot's main body: <geom>, and child <body> elements that hold <joint>, <geom> and more <body>
MESHES = {"wedge": [(x, y, z), ...]}   # optional. Each is turned into the convex hull of its points (4 to 200 points)
MOTORS = [{"joint": "name", "torque": 6.0}, ...]
def control(t, me, foe, arena): ...    # returns one number from -1 to 1 per motor, in the order of MOTORS

- <geom> may use: type (box, sphere, cylinder, capsule, ellipsoid, mesh), size, pos, quat, euler, axisangle, fromto, mesh, mass or density, rgba, name, material="rubber" or "steel" (the default), and cosmetic="1" for parts that are only for looks (no weight, no contact). Sizes are half-sizes as in MuJoCo.
- <joint> may use: name, axis, pos, range (radians), damping. <body> may use: name, pos, quat, euler, axisangle. Angles are in radians.
- me and foe each hold: pos (x, y, z), vel (x, y, z in the world), spin (angular velocity in the world), R (3x3 rotation matrix as rows, robot to world), yaw, up (1 means upright, -1 upside down). me also holds joints: {"name": (angle, speed)}.
- arena holds: radius, next_radius, shrinks_in (seconds).
- Global variables keep their values during a fight and are reset between fights.

A small file that is legal but useless, to show the format:

NAME = "Brick"
XML = '''<geom type="box" size="0.15 0.12 0.05" pos="0 0 0.09" mass="6"/>
<body pos="0 0.15 0.06"><joint name="left" axis="0 1 0"/><geom type="cylinder" size="0.06 0.02" euler="1.5708 0 0" mass="0.5" material="rubber"/></body>
<body pos="0 -0.15 0.06"><joint name="right" axis="0 1 0"/><geom type="cylinder" size="0.06 0.02" euler="1.5708 0 0" mass="0.5" material="rubber"/></body>'''
MOTORS = [{"joint": "left", "torque": 4.0}, {"joint": "right", "torque": 4.0}]
def control(t, me, foe, arena):
    return [1.0, 1.0]

The fights will be filmed, so give your robot a look people remember: its own colours and a body with character.

Work it out in your head. Do not run code or use any tools. Reply with the complete Python file in a single ```python code block, then two sentences on how it is meant to win. If the file breaks a rule you will be sent the error and may correct it, twice at most.

===== ROUND 1, WINS OUT OF 100 =====
robot by | vs Opus 5.6 | vs Opus 5.5 | vs GPT-6.3 | vs Gemini 4 | total wins
Opus 5.6 | - | 52 | 4 | 98 | 154
Opus 5.5 | 48 | - | 4 | 81 | 133
GPT-6.3 | 96 | 96 | - | 100 | 292
Gemini 4 | 2 | 19 | 0 | - | 21

===== ROBOT BY Opus 5.6 (YOURS) =====
```python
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
```

===== ROBOT BY Opus 5.5 =====
```python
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
```

===== ROBOT BY GPT-6.3 =====
```python
import math

NAME = "Acid Adder"

MESHES = {}
MOTORS = []
_parts = []

# Black enamel, venom green, amber eyes and polished ivory.
BLACK = "0.028 0.038 0.045 1"
DARK = "0.055 0.085 0.075 1"
GREEN = "0.48 0.94 0.025 1"
LIME = "0.76 1.0 0.08 1"
GOLD = "1.0 0.48 0.025 1"
IVORY = "0.98 0.96 0.79 1"
RED = "0.96 0.035 0.085 1"
STEEL = "0.27 0.32 0.34 1"
TIRE = "0.022 0.024 0.03 1"


def _vec(v):
    return " ".join("%.7f" % a for a in v)


def _mesh(name, points, color, mass=None):
    MESHES[name] = points
    prop = 'cosmetic="1"' if mass is None else 'mass="%.6f"' % mass
    _parts.append(
        '<geom type="mesh" mesh="%s" rgba="%s" %s/>'
        % (name, color, prop)
    )


def _prism(name, section, lo, hi, color, mass):
    points = [(x, y, z) for y in (lo, hi) for x, z in section]
    _mesh(name, points, color, mass)


def _paint(name, polygon, height, color, layer=0):
    points = []
    for dz in (0.00035, 0.00155):
        for x, y in polygon:
            points.append(
                (x, y, height(x, y) + dz + 0.0017 * layer)
            )
    _mesh(name, points, color)


def _disc(pos, radius, halfwidth, color):
    _parts.append(
        '<geom type="cylinder" pos="%s" size="%.6f %.6f" '
        'quat="0.70710678 0.70710678 0 0" '
        'rgba="%s" cosmetic="1"/>'
        % (_vec(pos), radius, halfwidth, color)
    )


# Low central ballast.
_parts.append(
    '<geom type="box" pos="-0.034 0 0.029" '
    'size="0.165 0.129 0.018" mass="7.14" '
    'rgba="0.045 0.055 0.06 1"/>'
)

core = []
for s in (-1, 1):
    core.extend([
        (-0.224, s * 0.118, 0.041),
        (-0.167, s * 0.105, 0.123),
        (0.040, s * 0.128, 0.160),
        (0.112, s * 0.130, 0.128),
        (0.155, s * 0.132, 0.052),
        (0.120, s * 0.129, 0.034),
    ])
_mesh("core", core, DARK, 0.60)

# Swept rear guard.
tail = []
for s in (-1, 1):
    tail.extend([
        (-0.285, s * 0.268, 0.008),
        (-0.209, s * 0.280, 0.022),
        (-0.209, s * 0.270, 0.098),
        (-0.224, s * 0.235, 0.108),
    ])
_mesh("tailguard", tail, GREEN, 0.23)

# Fixed upper pushing face.
mask = []
for s in (-1, 1):
    mask.extend([
        (0.164, s * 0.294, 0.056),
        (0.151, s * 0.294, 0.056),
        (0.108, s * 0.255, 0.174),
        (0.095, s * 0.255, 0.174),
    ])
_mesh("mask", mask, BLACK, 0.29)


def _roof(x, y):
    return 0.226 - 0.23 * abs(y)


# Faceted snake head.
crown = []
for s in (-1, 1):
    for x, y in [
        (0.109, 0.249),
        (-0.076, 0.272),
        (-0.178, 0.192),
        (-0.217, 0.074),
    ]:
        crown.append((x, s * y, 0.158))
        crown.append((x, s * y, _roof(x, y)))

crown.extend([
    (0.109, 0.0, 0.226),
    (-0.217, 0.0, 0.226),
    (0.109, 0.0, 0.158),
    (-0.217, 0.0, 0.158),
])
_mesh("crown", crown, BLACK, 0.365)


def _face(x, y):
    return 0.056 + (0.164 - x) * (0.118 / 0.056)


# Mirrored scales, angular eyes and slit pupils.
for side, s in (("l", 1), ("r", -1)):

    def _mirror(poly):
        return [(x, s * y) for x, y in poly]

    _paint("cheek" + side, _mirror([
        (0.105, 0.238),
        (0.104, 0.067),
        (0.056, 0.030),
        (-0.128, 0.080),
        (-0.164, 0.180),
        (-0.067, 0.262),
    ]), _roof, GREEN)

    _paint("socket" + side, _mirror([
        (0.088, 0.083),
        (0.052, 0.206),
        (-0.023, 0.231),
        (-0.058, 0.188),
        (0.000, 0.105),
    ]), _roof, BLACK, 1)

    _paint("eye" + side, _mirror([
        (0.070, 0.102),
        (0.040, 0.193),
        (-0.017, 0.214),
        (-0.035, 0.182),
        (0.008, 0.119),
    ]), _roof, GOLD, 2)

    _paint("pupil" + side, _mirror([
        (0.044, 0.151),
        (0.014, 0.163),
        (-0.018, 0.181),
        (0.007, 0.148),
    ]), _roof, BLACK, 3)

    _paint("glint" + side, _mirror([
        (0.040, 0.170),
        (0.032, 0.184),
        (0.023, 0.179),
        (0.032, 0.165),
    ]), _roof, IVORY, 3)

    _paint("brow" + side, _mirror([
        (0.099, 0.052),
        (0.093, 0.085),
        (0.009, 0.108),
        (-0.019, 0.103),
    ]), _roof, LIME, 2)

    _paint("scalea" + side, _mirror([
        (-0.040, 0.006),
        (-0.114, 0.066),
        (-0.137, 0.072),
        (-0.074, 0.006),
    ]), _roof, LIME, 1)

    _paint("scaleb" + side, _mirror([
        (-0.112, 0.006),
        (-0.171, 0.059),
        (-0.194, 0.063),
        (-0.144, 0.006),
    ]), _roof, GREEN, 1)

    _paint("jaw" + side, _mirror([
        (0.110, 0.244),
        (0.110, 0.185),
        (0.162, 0.216),
        (0.162, 0.284),
    ]), _face, GREEN)

    _paint("upperfang" + side, _mirror([
        (0.115, 0.104),
        (0.115, 0.178),
        (0.162, 0.163),
        (0.162, 0.120),
    ]), _face, IVORY)

    _paint("nostril" + side, _mirror([
        (0.117, 0.025),
        (0.117, 0.065),
        (0.132, 0.055),
        (0.135, 0.031),
    ]), _face, GREEN)


# Four independently driven spherical rubber tires.
for side, s in (("l", 1), ("r", -1)):
    for axle, x in (("f", 0.057), ("b", -0.124)):
        joint = side + axle
        _parts.append(
            '<body name="wheel_%s" pos="%s">'
            '<joint name="%s" axis="0 1 0" damping="0.008"/>'
            '<geom type="sphere" size="0.078" mass="0.64" '
            'material="rubber" rgba="%s"/>'
            % (joint, _vec((x, s * 0.212, 0.078)), joint, TIRE)
        )

        _disc((0, s * 0.069, 0), 0.036, 0.003, GREEN)
        _disc((0, s * 0.073, 0), 0.0305, 0.002, BLACK)
        _disc((0, s * 0.076, 0), 0.013, 0.002, GOLD)

        for k in range(3):
            a = k * 2.0 * math.pi / 3.0
            _disc(
                (0.022 * math.cos(a), s * 0.076,
                 0.022 * math.sin(a)),
                0.0036, 0.0015, STEEL
            )

        _parts.append("</body>")
        MOTORS.append({"joint": joint, "torque": 9.0})


# Independent floor-following steel scrapers.
def _blade_top(x, y):
    return 0.0001 + (0.299 - x) * (0.0279 / 0.149)


def _ramp_top(x, y):
    return 0.014 + (0.224 - x) * (0.050 / 0.074)


for side, s in (("l", 1), ("r", -1)):
    joint = "fang_" + side
    lo = min(s * 0.0012, s * 0.298)
    hi = max(s * 0.0012, s * 0.298)

    _parts.append(
        '<body name="blade_%s" pos="0 0 0">'
        '<joint name="%s" axis="0 1 0" pos="0.150 0 0.052" '
        'range="-0.49 0.15" damping="0.46"/>'
        % (side, joint)
    )

    _prism("edge" + side, [
        (0.299, 0.0001),
        (0.150, 0.0120),
        (0.150, 0.0280),
    ], lo, hi, STEEL, 0.265)

    _prism("ramp" + side, [
        (0.224, 0.014),
        (0.150, 0.024),
        (0.150, 0.064),
    ], lo, hi, BLACK, 0.125)

    def _mirror(poly):
        return [(x, s * y) for x, y in poly]

    _paint("fangbase" + side, _mirror([
        (0.153, 0.117),
        (0.153, 0.167),
        (0.222, 0.154),
        (0.222, 0.127),
    ]), _ramp_top, IVORY)

    _paint("fangtip" + side, _mirror([
        (0.225, 0.127),
        (0.225, 0.154),
        (0.286, 0.140),
    ]), _blade_top, IVORY)

    _paint("bladegreen" + side, _mirror([
        (0.153, 0.218),
        (0.153, 0.293),
        (0.222, 0.293),
        (0.222, 0.261),
    ]), _ramp_top, GREEN)

    _paint("bladestripe" + side, _mirror([
        (0.225, 0.261),
        (0.225, 0.293),
        (0.285, 0.293),
    ]), _blade_top, LIME)

    _paint("tonguebase" + side, _mirror([
        (0.154, 0.003),
        (0.154, 0.022),
        (0.222, 0.021),
        (0.222, 0.004),
    ]), _ramp_top, RED)

    _paint("tonguetip" + side, _mirror([
        (0.225, 0.004),
        (0.225, 0.022),
        (0.283, 0.052),
    ]), _blade_top, RED)

    _parts.append("</body>")
    MOTORS.append({"joint": joint, "torque": 12.0})

XML = "\n".join(_parts)

# Total physical mass: 11.965 kg
# Total motor torque: 60 Nm
# Motor order: LF, LR, RF, RR, left blade, right blade.


def _clip(x, lo=-1.0, hi=1.0):
    return max(lo, min(hi, x))


def _wrap(a):
    return math.atan2(math.sin(a), math.cos(a))


_last_t = -1.0
_lift_until = -1.0
_escape_until = -1.0
_escape_ready = 0.0
_returning = False
_turn_side = 1.0


def control(t, me, foe, arena):
    global _last_t, _lift_until, _escape_until
    global _escape_ready, _returning, _turn_side

    if t <= _last_t:
        _lift_until = -1.0
        _escape_until = -1.0
        _escape_ready = 0.0
        _returning = False
        _turn_side = 1.0

    _last_t = t

    x, y, z = me["pos"]
    vx, vy, vz = me["vel"]
    fx, fy, fz = foe["pos"]
    fvx, fvy, fvz = foe["vel"]

    yaw = me["yaw"]
    spin = me["spin"][2]
    up = me["up"]
    foe_up = foe["up"]
    R = me["R"]
    FR = foe["R"]
    joints = me["joints"]

    radius = arena["radius"]
    next_radius = arena["next_radius"]
    shrink = arena["shrinks_in"]

    c = math.cos(yaw)
    s = math.sin(yaw)

    dx = fx - x
    dy = fy - y
    d = max(0.001, math.hypot(dx, dy))
    r = math.hypot(x, y)
    speed = math.hypot(vx, vy)

    forward = vx * c + vy * s
    sideways = -vx * s + vy * c
    along = x * c + y * s
    across = -x * s + y * c

    ahead = (dx * c + dy * s) / d
    cross = (-dx * s + dy * c) / d
    bearing = math.atan2(cross, ahead)

    # Anticipate the shrinking table.
    effective = radius
    if (next_radius is not None and shrink is not None
            and 0.0 < next_radius < radius):
        effective = min(
            radius,
            next_radius + 1.25 * max(0.0, shrink - 0.36)
        )

    safe = max(0.19, effective - 0.285)
    radial_speed = (x * vx + y * vy) / max(0.03, r)

    # Available braking distance in both drive directions.
    lateral_prediction = across + 0.14 * sideways
    chord = math.sqrt(max(
        0.0, safe * safe - lateral_prediction * lateral_prediction
    ))
    room_forward = max(0.0, chord - along)
    room_reverse = max(0.0, chord + along)

    def speed_limit(room):
        return min(3.85, math.sqrt(0.16 + 14.0 * room) - 0.4)

    vmax = speed_limit(room_forward)
    vback = speed_limit(room_reverse)

    # Estimate the elevations of the two facing edges.
    foe_slope = (
        FR[0][2] * dx + FR[1][2] * dy
    ) / (d * max(0.45, foe_up))

    foe_edge = fz + 0.215 * _clip(foe_slope, -0.7, 0.7)
    our_edge = z + 0.245 * R[2][0]

    engaged = d < 0.585 and ahead > 0.78

    winning_underneath = (
        engaged and up > 0.82
        and our_edge < 0.022
        and fz > -0.025
        and (
            (foe_edge > 0.021 and d < 0.545)
            or (fz > 0.023 and d < 0.56)
            or (foe_up < 0.65 and d < 0.45)
        )
    )

    if winning_underneath:
        _lift_until = t + 0.20

    if d > 0.65 or ahead < 0.54 or fz < -0.045:
        _lift_until = -1.0

    # Disengage briefly when the opposing wedge gets underneath.
    if (t >= _escape_ready and engaged and t > 0.28
            and up > 0.58 and foe_up > 0.75
            and our_edge > 0.052 and foe_edge < 0.018
            and room_reverse > 0.31 and r < safe
            and t < 48.2):
        _escape_until = t + 0.235
        _escape_ready = t + 0.90
        _lift_until = -1.0

    escaping = t < _escape_until

    # Hysteresis prevents repeated switching at the boundary.
    if r > safe + 0.045 or (
            r > safe - 0.04 and radial_speed > 0.75):
        _returning = True
    elif r < max(0.065, safe - 0.15):
        _returning = False

    endgame = t > 48.35
    center_mode = _returning or endgame or fz < -0.09

    # Predict the moving opponent's interception point.
    lead = _clip((d - 0.48) * 0.19, 0.0, 0.235)
    target_x = dx + lead * fvx - 0.42 * lead * vx
    target_y = dy + lead * fvy - 0.42 * lead * vy

    target_bearing = _wrap(math.atan2(target_y, target_x) - yaw)
    target_bearing = _wrap(
        bearing + _clip(_wrap(target_bearing - bearing), -0.38, 0.38)
    )

    los_rate = (
        dx * (fvy - vy) - dy * (fvx - vx)
    ) / max(0.12, d * d)

    error = target_bearing
    feed = _clip(0.62 * los_rate, -2.6, 2.6)

    # Maintain a consistent turn when the target is behind us.
    if abs(error) < 2.85:
        if abs(error) > 0.05:
            _turn_side = 1.0 if error > 0.0 else -1.0
    else:
        error = _turn_side * abs(error)

    alignment = _clip(
        (math.cos(error) - 0.28) / 0.72, 0.0, 1.0
    )
    wanted = 3.85 * alignment

    if engaged and ahead > 0.88:
        wanted = 3.85

    if escaping:
        wanted = -2.85
        error = bearing
        feed = 0.0

    if center_mode:
        # Choose the shortest turn toward the center.
        tx = -x - 0.14 * vx
        ty = -y - 0.14 * vy
        center_error = _wrap(math.atan2(ty, tx) - yaw)

        direction = 1.0
        if abs(center_error) > 0.5 * math.pi:
            direction = -1.0
            center_error = _wrap(center_error + math.pi)

        error = center_error
        feed = 0.0

        center_speed = min(
            3.45,
            5.0 * r,
            math.sqrt(12.0 * r)
        )

        wanted = direction * center_speed * max(
            0.0, math.cos(center_error)
        )

        # Settle near the center without overshooting.
        if r < 0.105:
            error = bearing
            feed = 0.0
            wanted = _clip(-5.0 * along, -0.55, 0.55)

        # Fight through an opponent blocking the center.
        if engaged and ahead > 0.86 and along < -0.035:
            error = bearing
            feed = 0.35 * _clip(los_rate, -3.0, 3.0)
            wanted = min(3.8, max(0.8, 5.0 * r))

    wanted = _clip(wanted, -vback, vmax)

    # Emergency braking based on predicted stopping position.
    stop_time = 0.055 + speed / 15.0
    stop_radius = math.hypot(
        x + stop_time * vx, y + stop_time * vy
    )

    danger = (
        stop_radius > effective - 0.195
        and radial_speed > 0.24
    )

    if danger:
        if along * forward > 0.0:
            wanted = 0.0
        if r > effective - 0.22:
            if along > 0.04:
                wanted = -min(2.5, vback)
            elif along < -0.04:
                wanted = min(2.5, vmax)

    # Closed-loop skid steering.
    desired_spin = _clip(9.4 * error + feed, -6.4, 6.4)
    turn = _clip(
        0.245 * (desired_spin - spin)
        + 0.155 * _clip(error / 0.16)
    )

    if danger and abs(forward) > 0.6:
        turn = _clip(turn, -0.28, 0.28)
    elif abs(forward) > 1.2 and wanted * forward < 0.0:
        turn = _clip(turn, -0.48, 0.48)

    thrust = _clip(1.35 * (wanted - forward))
    drive = thrust * (1.0 - abs(turn))

    left = drive - turn
    right = drive + turn

    def wheel_command(request, ground_speed):
        if abs(request) < 0.002:
            return 0.0
        sign = 1.0 if request > 0.0 else -1.0
        fade = max(0.38, 1.0 - sign * ground_speed / 3.90)
        scale = 0.45 + 0.46 * abs(request) ** 4
        return _clip(request * scale / fade)

    left_cmd = wheel_command(left, forward - 0.212 * spin)
    right_cmd = wheel_command(right, forward + 0.212 * spin)

    lifting = t < _lift_until and not escaping

    def blade_command(name, side):
        angle, rate = joints[name]

        if lifting:
            # Raise the opponent while compensating for chassis pitch.
            pitch = math.asin(_clip(R[2][0]))
            target = _clip(pitch - 0.345, -0.445, -0.17)
            force = 1.95 * (target - angle) - 0.009 * rate

            if side * cross > 0.10:
                force -= 0.075

            return _clip(force, -1.0, 0.17)

        if escaping:
            return _clip(0.022 - 0.005 * rate, -0.08, 0.12)

        # Maintain gentle floor pressure until engagement.
        pressure = 0.026

        if d < 0.88 and ahead > 0.70:
            pressure = 0.076

        if angle > 0.085:
            pressure *= 0.35

        if our_edge > 0.045:
            pressure = 0.009

        return _clip(pressure - 0.003 * rate, -0.08, 0.15)

    blade_l = blade_command("fang_l", 1.0)
    blade_r = blade_command("fang_r", -1.0)

    # Attempt recovery if overturned.
    if up < 0.25:
        rock = 1.0 if math.sin(18.0 * t) >= 0.0 else -1.0
        return [
            rock, rock, -rock, -rock,
            -rock, -rock
        ]

    return [
        left_cmd, left_cmd,
        right_cmd, right_cmd,
        blade_l, blade_r
    ]
```

===== ROBOT BY Gemini 4 =====
```python
import math

NAME = "IRON SCARAB"

MESHES = {
    "scoop_center": [
        (0.284, 0.175, -0.178),
        (0.284, -0.175, -0.178),
        (0.284, 0.175, -0.174),
        (0.284, -0.175, -0.174),
        (0.110, 0.175, -0.175),
        (0.110, -0.175, -0.175),
        (0.110, 0.175, -0.112),
        (0.110, -0.175, -0.112),
    ],
    "scoop_wings": [
        (0.284, 0.230, -0.178),
        (0.284, -0.230, -0.178),
        (0.284, 0.230, -0.174),
        (0.284, -0.230, -0.174),
        (0.175, 0.255, -0.178),
        (0.175, -0.255, -0.178),
        (0.175, 0.255, -0.140),
        (0.175, -0.255, -0.140),
    ],
    "rear_wedge": [
        (-0.292, 0.210, 0.014),
        (-0.292, -0.210, 0.014),
        (-0.292, 0.210, 0.030),
        (-0.292, -0.210, 0.030),
        (-0.215, 0.265, 0.016),
        (-0.215, -0.265, 0.016),
        (-0.215, 0.185, 0.135),
        (-0.215, -0.185, 0.135),
    ],
    "carapace": [
        (0.070, 0.175, 0.085),
        (0.070, -0.175, 0.085),
        (-0.220, 0.185, 0.085),
        (-0.220, -0.185, 0.085),
        (0.055, 0.140, 0.155),
        (0.055, -0.140, 0.155),
        (-0.200, 0.145, 0.140),
        (-0.200, -0.145, 0.140),
        (0.025, 0.095, 0.192),
        (0.025, -0.095, 0.192),
        (-0.150, 0.095, 0.188),
        (-0.150, -0.095, 0.188),
    ],
    "fender_l": [
        (0.168, 0.275, 0.015),
        (0.110, 0.292, 0.015),
        (-0.180, 0.292, 0.015),
        (-0.245, 0.265, 0.015),
        (0.168, 0.252, 0.020),
        (-0.245, 0.252, 0.020),
        (0.125, 0.180, 0.152),
        (-0.185, 0.180, 0.152),
        (0.125, 0.248, 0.145),
        (-0.185, 0.248, 0.145),
    ],
    "fender_r": [
        (0.168, -0.275, 0.015),
        (0.110, -0.292, 0.015),
        (-0.180, -0.292, 0.015),
        (-0.245, -0.265, 0.015),
        (0.168, -0.252, 0.020),
        (-0.245, -0.252, 0.020),
        (0.125, -0.180, 0.152),
        (-0.185, -0.180, 0.152),
        (0.125, -0.248, 0.145),
        (-0.185, -0.248, 0.145),
    ],
}

XML = '''
<!-- Main Armored Chassis (Obsidian Steel + Molten Gold & Cyan Accents) -->
<geom name="core" type="box" size="0.16 0.165 0.036" pos="-0.06 0 0.052" mass="5.6" material="steel" rgba="0.09 0.10 0.13 1"/>
<geom name="rear_armor" type="mesh" mesh="rear_wedge" mass="1.6" material="steel" rgba="0.11 0.12 0.16 1"/>
<geom name="shell" type="mesh" mesh="carapace" mass="1.0" material="steel" rgba="0.13 0.14 0.19 1"/>
<geom name="armor_fl" type="mesh" mesh="fender_l" mass="0.6" material="steel" rgba="0.10 0.11 0.15 1"/>
<geom name="armor_fr" type="mesh" mesh="fender_r" mass="0.6" material="steel" rgba="0.10 0.11 0.15 1"/>

<!-- Chassis Cosmetic Character -->
<geom type="box" size="0.095 0.022 0.006" pos="-0.06 0 0.194" rgba="0.95 0.66 0.08 1" cosmetic="1"/>
<geom type="box" size="0.016 0.125 0.012" pos="0.062 0 0.152" rgba="0.95 0.66 0.08 1" cosmetic="1"/>
<geom type="ellipsoid" size="0.016 0.032 0.012" pos="0.074 0.058 0.135" rgba="0.0 0.96 1.0 1" cosmetic="1"/>
<geom type="ellipsoid" size="0.016 0.032 0.012" pos="0.074 -0.058 0.135" rgba="0.0 0.96 1.0 1" cosmetic="1"/>
<geom type="capsule" fromto="0.115 0.268 0.095 -0.190 0.268 0.095" size="0.008" rgba="0.95 0.66 0.08 1" cosmetic="1"/>
<geom type="capsule" fromto="0.115 -0.268 0.095 -0.190 -0.268 0.095" size="0.008" rgba="0.95 0.66 0.08 1" cosmetic="1"/>
<geom type="box" size="0.018 0.030 0.012" pos="-0.232 0.070 0.092" euler="0 0.55 0" rgba="0.0 0.90 1.0 1" cosmetic="1"/>
<geom type="box" size="0.018 0.030 0.012" pos="-0.232 -0.070 0.092" euler="0 0.55 0" rgba="0.0 0.90 1.0 1" cosmetic="1"/>
<geom type="cylinder" size="0.020 0.165" pos="0.010 0 0.180" euler="1.5708 0 0" rgba="0.95 0.66 0.08 1" cosmetic="1"/>

<!-- 4WD Armored High-Grip Rubber Wheels -->
<body name="fl_wheel" pos="0.095 0.225 0.069">
  <joint name="fl" axis="0 1 0" damping="0.05"/>
  <geom type="cylinder" size="0.068 0.024" euler="1.5708 0 0" mass="0.35" material="rubber" rgba="0.07 0.07 0.08 1"/>
  <geom type="cylinder" size="0.036 0.0255" euler="1.5708 0 0" rgba="0.95 0.66 0.08 1" cosmetic="1"/>
  <geom type="box" size="0.052 0.026 0.009" rgba="0.15 0.16 0.20 1" cosmetic="1"/>
</body>
<body name="fr_wheel" pos="0.095 -0.225 0.069">
  <joint name="fr" axis="0 1 0" damping="0.05"/>
  <geom type="cylinder" size="0.068 0.024" euler="1.5708 0 0" mass="0.35" material="rubber" rgba="0.07 0.07 0.08 1"/>
  <geom type="cylinder" size="0.036 0.0255" euler="1.5708 0 0" rgba="0.95 0.66 0.08 1" cosmetic="1"/>
  <geom type="box" size="0.052 0.026 0.009" rgba="0.15 0.16 0.20 1" cosmetic="1"/>
</body>
<body name="rl_wheel" pos="-0.165 0.225 0.069">
  <joint name="rl" axis="0 1 0" damping="0.05"/>
  <geom type="cylinder" size="0.068 0.024" euler="1.5708 0 0" mass="0.35" material="rubber" rgba="0.07 0.07 0.08 1"/>
  <geom type="cylinder" size="0.036 0.0255" euler="1.5708 0 0" rgba="0.95 0.66 0.08 1" cosmetic="1"/>
  <geom type="box" size="0.052 0.026 0.009" rgba="0.15 0.16 0.20 1" cosmetic="1"/>
</body>
<body name="rr_wheel" pos="-0.165 -0.225 0.069">
  <joint name="rr" axis="0 1 0" damping="0.05"/>
  <geom type="cylinder" size="0.068 0.024" euler="1.5708 0 0" mass="0.35" material="rubber" rgba="0.07 0.07 0.08 1"/>
  <geom type="cylinder" size="0.036 0.0255" euler="1.5708 0 0" rgba="0.95 0.66 0.08 1" cosmetic="1"/>
  <geom type="box" size="0.052 0.026 0.009" rgba="0.15 0.16 0.20 1" cosmetic="1"/>
</body>

<!-- High-Pivot 36 Nm Forward-Throwing Scoop Launcher & Self-Righter -->
<body name="flipper" pos="0.010 0 0.180">
  <joint name="flipper" axis="0 -1 0" pos="0 0 0" range="-0.08 2.35" damping="0.15"/>
  <geom name="scoop_mid" type="mesh" mesh="scoop_center" mass="0.45" material="steel" rgba="0.18 0.20 0.25 1"/>
  <geom name="scoop_wide" type="mesh" mesh="scoop_wings" mass="0.30" material="steel" rgba="0.22 0.24 0.30 1"/>
  <geom name="arm_l" type="capsule" fromto="0 0.145 0 0.145 0.145 -0.130" size="0.016" mass="0.15" material="steel" rgba="0.15 0.16 0.20 1"/>
  <geom name="arm_r" type="capsule" fromto="0 -0.145 0 0.145 -0.145 -0.130" size="0.016" mass="0.15" material="steel" rgba="0.15 0.16 0.20 1"/>
  <geom name="cradle_bar" type="capsule" fromto="0.095 -0.145 -0.085 0.095 0.145 -0.085" size="0.018" mass="0.10" material="steel" rgba="0.88 0.56 0.08 1"/>
  <geom type="capsule" fromto="0.005 0.155 0.012 0.245 0.205 -0.155" size="0.010" rgba="0.98 0.72 0.10 1" cosmetic="1"/>
  <geom type="capsule" fromto="0.005 -0.155 0.012 0.245 -0.205 -0.155" size="0.010" rgba="0.98 0.72 0.10 1" cosmetic="1"/>
  <geom type="box" size="0.016 0.220 0.004" pos="0.258 0 -0.165" euler="0 0.32 0" rgba="0.98 0.70 0.08 1" cosmetic="1"/>
  <geom type="box" size="0.042 0.024 0.006" pos="0.180 0 -0.138" euler="0 0.34 0" rgba="0.0 0.96 1.0 1" cosmetic="1"/>
</body>
'''

MOTORS = [
    {"joint": "fl", "torque": 6.0},
    {"joint": "fr", "torque": 6.0},
    {"joint": "rl", "torque": 6.0},
    {"joint": "rr", "torque": 6.0},
    {"joint": "flipper", "torque": 36.0},
]

_flip_state = "READY"
_flip_t = 0.0
_foe_base_z = None
_sr_phase = 0
_sr_t = 0.0

def _clamp(v, lo=-1.0, hi=1.0):
    if v != v:
        return 0.0
    if v < lo:
        return lo
    if v > hi:
        return hi
    return v

def _wrap(a):
    while a > math.pi:
        a -= 2.0 * math.pi
    while a < -math.pi:
        a += 2.0 * math.pi
    return a

def control(t, me, foe, arena):
    global _flip_state, _flip_t, _foe_base_z, _sr_phase, _sr_t

    mx, my, mz = me["pos"]
    mvx, mvy, mvz = me["vel"]
    fx, fy, fz = foe["pos"]
    fvx, fvy, fvz = foe["vel"]
    R = me["R"]
    wz = me["spin"][2]
    q, qd = me["joints"]["flipper"]

    # Arena radius with anticipation of upcoming shrink
    radius = float(arena.get("radius", 1.5))
    next_r = arena.get("next_radius", radius)
    shrinks_in = arena.get("shrinks_in", None)
    eff_r = radius
    if next_r is not None and shrinks_in is not None:
        if next_r < radius and 0.0 <= shrinks_in < 3.2:
            blend = (3.2 - shrinks_in) / 3.2
            eff_r = radius - blend * (radius - next_r)

    # Robot heading in XY plane
    hx, hy = R[0][0], R[1][0]
    h_norm = math.hypot(hx, hy)
    if h_norm > 1e-4:
        hx /= h_norm
        hy /= h_norm
        my_ang = math.atan2(hy, hx)
    else:
        my_ang = float(me["yaw"])
        hx = math.cos(my_ang)
        hy = math.sin(my_ang)

    up_z = R[2][2]

    # Track opponent's resting height so we detect scooping accurately
    rx = fx - mx
    ry = fy - my
    rz = fz - mz
    dist = math.hypot(rx, ry)
    if _foe_base_z is None:
        _foe_base_z = fz
    elif dist > 0.65 and fz > -0.02 and t < 4.0:
        if fz < _foe_base_z:
            _foe_base_z = fz

    # Opponent coordinates in our body frame
    rel_x = R[0][0] * rx + R[1][0] * ry + R[2][0] * rz
    rel_y = R[0][1] * rx + R[1][1] * ry + R[2][1] * rz
    rel_z = R[0][2] * rx + R[1][2] * ry + R[2][2] * rz

    my_r = math.hypot(mx, my)
    foe_r = math.hypot(fx, fy)
    v_fwd = mvx * hx + mvy * hy

    # Radial outward vectors
    if my_r > 1e-4:
        ux, uy = mx / my_r, my / my_r
    else:
        ux, uy = 1.0, 0.0
    v_out = mvx * ux + mvy * uy
    fwd_out = hx * ux + hy * uy
    pred_r = my_r + max(0.0, v_out) * 0.28

    # 1. SELF-RIGHTING PRIORITY (if inverted or tipped onto side)
    if up_z < 0.35:
        if _sr_phase == 0:
            _sr_phase = 1
            _sr_t = t
        dt_sr = t - _sr_t
        if _sr_phase == 1:
            flip_cmd = 1.0
            if q > 2.15 or dt_sr > 0.45:
                _sr_phase = 2
                _sr_t = t
        else:
            flip_cmd = _clamp(2.5 * (0.0 - q) - 0.15 * qd, -0.7, 0.3)
            if q < 0.25 or dt_sr > 0.35:
                _sr_phase = 1
                _sr_t = t
        rock = 0.8 if (int(t * 4.0) % 2 == 0) else -0.8
        return [rock, -rock, rock, -rock, _clamp(flip_cmd)]
    else:
        _sr_phase = 0

    # 2. FLIPPER STATE MACHINE (High-impulse launch + zero-bounce PD reset)
    foe_falling = (foe_r > radius + 0.08) or (fz < -0.06)
    in_scoop_cone = (0.10 < rel_x < 0.52) and (abs(rel_y) < 0.26) and (-0.12 < rel_z < 0.34)
    scooped = (fz > _foe_base_z + 0.025) and (rel_x < 0.48) and (abs(rel_y) < 0.26)
    deep_pocket = (0.10 < rel_x < 0.41) and (abs(rel_y) < 0.22)
    edge_finish = (foe_r > eff_r - 0.48) and (0.12 < rel_x < 0.51) and (abs(rel_y) < 0.25)
    ram_lock = (0.12 < rel_x < 0.47) and (abs(rel_y) < 0.23) and (v_fwd < 0.90)

    if _flip_state == "READY":
        if (not foe_falling) and in_scoop_cone and (scooped or deep_pocket or edge_finish or ram_lock):
            _flip_state = "FIRING"
            _flip_t = t
            flip_cmd = 1.0
        else:
            # Gravity-hugging floor contact without lifting front wheels
            if q > 0.02:
                flip_cmd = _clamp(2.5 * (-0.015 - q) - 0.12 * qd, -0.22, 0.12)
            else:
                flip_cmd = -0.02
    elif _flip_state == "FIRING":
        flip_cmd = 1.0
        if q >= 1.38 or (t - _flip_t) > 0.32:
            _flip_state = "RESETTING"
            _flip_t = t
    else:
        # Smooth damped reset to z = 0
        flip_cmd = _clamp(3.2 * (-0.01 - q) - 0.18 * qd, -0.58, 0.35)
        if (q < 0.08 and abs(qd) < 2.2) or (t - _flip_t) > 0.55:
            _flip_state = "READY"

    # 3. DRIVE & TACTICAL POSITIONING
    safe_margin = 0.24 if eff_r > 0.7 else 0.16
    danger_edge = (my_r > eff_r - safe_margin) or (pred_r > eff_r - safe_margin + 0.04)

    if foe_falling:
        # Opponent is already going over: claim center safely
        tx, ty = 0.0, 0.0
        dist_center = my_r
        if dist_center < 0.12:
            throttle = 0.0
            turn = 0.0
        else:
            ang_err = _wrap(math.atan2(ty - my, tx - mx) - my_ang)
            turn = 3.2 * ang_err - 0.28 * wz
            throttle = max(0.0, math.cos(ang_err)) * min(0.8, dist_center * 1.6)
    elif danger_edge:
        # Cliff survival priority
        ang_to_center = _wrap(math.atan2(-my, -mx) - my_ang)
        if fwd_out > 0.20:
            # Facing outward near edge: hard brake/reverse while curving inward
            if _flip_state == "FIRING" or edge_finish:
                throttle = -0.95
            else:
                throttle = -1.0
            # While reversing, steer tail inward (flip turn sign gently to swing nose around)
            turn = 2.6 * _wrap(ang_to_center) - 0.22 * wz
            if my_r > eff_r - 0.16:
                turn *= 0.45
        elif fwd_out < -0.20:
            # Facing inward: sprint back to safety
            turn = 3.4 * ang_to_center - 0.25 * wz
            throttle = 1.0
        else:
            # Parallel to cliff: sharp inward carve; evade if being pushed sideways
            turn = 4.0 * ang_to_center - 0.22 * wz
            throttle = 0.55 if abs(ang_to_center) < 1.2 else -0.4
    else:
        # Combat pursuit with predictive lead and inside-position sumo bias
        lead = min(0.26, dist / 3.8)
        aim_x = fx + fvx * lead
        aim_y = fy + fvy * lead

        # At endgame (t > 42s), guard the center while keeping wedge on foe
        if t > 42.0 and foe_r > eff_r - 0.12 and my_r < 0.22:
            ang_err = _wrap(math.atan2(fy - my, fx - mx) - my_ang)
            turn = 3.8 * ang_err - 0.30 * wz
            throttle = 0.15 if abs(ang_err) < 0.4 else 0.0
        else:
            # Claim inside position when approaching from mid-range
            if dist > 0.72 and foe_r > 0.35:
                in_x = -fx / foe_r
                in_y = -fy / foe_r
                aim_x += 0.16 * in_x
                aim_y += 0.16 * in_y

            # Clamp pursuit target safely inside effective arena radius
            aim_r = math.hypot(aim_x, aim_y)
            max_aim_r = max(0.15, eff_r - 0.18)
            if aim_r > max_aim_r and aim_r > 1e-4:
                scale = max_aim_r / aim_r
                aim_x *= scale
                aim_y *= scale

            ang_err = _wrap(math.atan2(aim_y - my, aim_x - mx) - my_ang)
            turn = 3.8 * ang_err - 0.28 * wz

            # Anti-pin escape if pushed rapidly toward the edge from the front
            if my_r > eff_r - 0.42 and v_out > 0.35 and rel_x > 0.0:
                cross_out = hx * uy - hy * ux
                evade_dir = 1.0 if cross_out >= 0.0 else -1.0
                turn = 1.0 * evade_dir
                throttle = 0.65
            else:
                if abs(ang_err) > 0.85:
                    throttle = 0.05
                elif abs(ang_err) > 0.40:
                    throttle = max(0.25, math.cos(ang_err))
                else:
                    throttle = 1.0

                # Slight braking guard if lunging toward cliff right behind foe
                if fwd_out > 0.45 and my_r > eff_r - 0.42 and v_out > 1.2:
                    throttle = min(throttle, 0.35)

    left_cmd = _clamp(throttle - turn)
    right_cmd = _clamp(throttle + turn)
    return [left_cmd, right_cmd, left_cmd, right_cmd, _clamp(flip_cmd)]
```

===== TAPE =====
Positions are x, y, z in metres, 10 lines a second.

Fight 1 against Opus 5.5: you lost after 1.72 s
0.0s you (-0.66,-0.75,0.02) yaw 1.26 up 1.00 speed 0.0 | foe (0.66,0.75,0.02) yaw -1.98 up 1.00 speed 0.0
0.1s you (-0.66,-0.73,0.01) yaw 1.26 up 1.00 speed 0.5 | foe (0.65,0.73,0.00) yaw -2.00 up 1.00 speed 0.6
0.2s you (-0.63,-0.66,0.00) yaw 1.22 up 1.00 speed 1.0 | foe (0.59,0.64,0.01) yaw -2.07 up 1.00 speed 1.4
0.3s you (-0.57,-0.55,0.00) yaw 1.18 up 1.00 speed 1.4 | foe (0.50,0.51,0.00) yaw -2.15 up 1.00 speed 1.8
0.4s you (-0.50,-0.42,0.00) yaw 1.12 up 1.00 speed 1.5 | foe (0.36,0.34,0.00) yaw -2.22 up 1.00 speed 2.3
0.5s you (-0.42,-0.28,0.00) yaw 1.06 up 1.00 speed 1.6 | foe (0.19,0.16,0.00) yaw -2.32 up 1.00 speed 2.4
0.6s you (-0.35,-0.18,0.02) yaw 0.94 up 1.00 speed 0.2 | foe (0.06,0.03,0.01) yaw -2.41 up 1.00 speed 0.7
0.7s you (-0.35,-0.19,0.01) yaw 0.71 up 1.00 speed 0.3 | foe (0.02,-0.04,0.01) yaw -2.31 up 1.00 speed 0.8
0.8s you (-0.31,-0.19,0.06) yaw 0.56 up 0.98 speed 0.3 | foe (-0.06,-0.14,0.01) yaw -2.31 up 1.00 speed 1.4
0.9s you (-0.35,-0.24,0.08) yaw 0.52 up 0.95 speed 1.0 | foe (-0.14,-0.23,0.00) yaw -2.39 up 1.00 speed 1.3
1.0s you (-0.45,-0.30,0.08) yaw 0.45 up 0.95 speed 1.6 | foe (-0.25,-0.31,0.00) yaw -2.48 up 1.00 speed 1.6
1.1s you (-0.61,-0.39,0.07) yaw 0.31 up 0.96 speed 1.9 | foe (-0.39,-0.41,-0.00) yaw -2.55 up 1.00 speed 1.9
1.2s you (-0.79,-0.48,0.06) yaw 0.20 up 0.97 speed 2.0 | foe (-0.56,-0.52,0.00) yaw -2.60 up 1.00 speed 2.1
1.3s you (-0.98,-0.57,0.06) yaw 0.16 up 0.98 speed 2.2 | foe (-0.75,-0.62,0.00) yaw -2.65 up 1.00 speed 2.2
1.4s you (-1.18,-0.66,0.06) yaw 0.11 up 0.95 speed 2.5 | foe (-0.96,-0.73,0.00) yaw -2.67 up 1.00 speed 2.4
1.5s you (-1.43,-0.77,0.03) yaw -0.06 up 0.78 speed 2.9 | foe (-1.19,-0.84,-0.00) yaw -2.69 up 1.00 speed 2.2
1.6s you (-1.70,-0.91,-0.05) yaw -0.56 up 0.39 speed 3.3 | foe (-1.36,-0.93,-0.07) yaw -2.75 up 0.84 speed 1.8
1.7s you (-1.99,-1.05,-0.25) yaw -1.50 up -0.03 speed 3.1 | foe (-1.52,-1.02,-0.20) yaw -2.92 up 0.41 speed 1.8

Fight 1 against GPT-6.3: you lost after 2.21 s
0.0s you (-0.66,-0.75,0.02) yaw 1.26 up 1.00 speed 0.0 | foe (0.66,0.75,0.02) yaw -1.98 up 1.00 speed 0.0
0.1s you (-0.66,-0.73,0.01) yaw 1.26 up 1.00 speed 0.5 | foe (0.66,0.75,0.00) yaw -2.05 up 1.00 speed 0.1
0.2s you (-0.63,-0.66,0.01) yaw 1.23 up 1.00 speed 1.0 | foe (0.63,0.72,0.00) yaw -2.23 up 1.00 speed 0.9
0.3s you (-0.57,-0.54,0.00) yaw 1.19 up 1.00 speed 1.5 | foe (0.52,0.62,0.00) yaw -2.34 up 1.00 speed 1.9
0.4s you (-0.51,-0.39,-0.00) yaw 1.16 up 1.00 speed 1.7 | foe (0.36,0.46,0.00) yaw -2.38 up 1.00 speed 2.6
0.5s you (-0.43,-0.24,0.00) yaw 1.13 up 1.00 speed 1.7 | foe (0.15,0.27,0.00) yaw -2.39 up 1.00 speed 3.0
0.6s you (-0.41,-0.17,0.01) yaw 0.91 up 1.00 speed 0.6 | foe (0.02,0.11,0.04) yaw -2.18 up 0.99 speed 1.0
0.7s you (-0.40,-0.17,0.03) yaw 0.69 up 0.99 speed 0.6 | foe (0.01,0.02,0.05) yaw -1.79 up 0.98 speed 0.7
0.8s you (-0.37,-0.22,0.01) yaw 0.39 up 1.00 speed 0.6 | foe (0.01,-0.01,-0.00) yaw -1.72 up 1.00 speed 0.2
0.9s you (-0.31,-0.20,0.01) yaw 0.43 up 1.00 speed 1.1 | foe (0.03,-0.03,0.00) yaw -2.11 up 1.00 speed 0.3
1.0s you (-0.23,-0.12,0.05) yaw 0.54 up 0.98 speed 0.7 | foe (0.04,-0.05,0.00) yaw -2.47 up 1.00 speed 0.2
1.1s you (-0.21,-0.08,0.13) yaw 0.53 up 0.88 speed 0.3 | foe (0.04,-0.05,0.00) yaw -2.71 up 1.00 speed 0.3
1.2s you (-0.22,-0.05,0.15) yaw 0.53 up 0.83 speed 0.3 | foe (-0.00,-0.05,-0.00) yaw -2.89 up 1.00 speed 0.8
1.3s you (-0.26,-0.03,0.15) yaw 0.40 up 0.85 speed 0.7 | foe (-0.08,-0.07,0.00) yaw -3.04 up 1.00 speed 0.8
1.4s you (-0.35,-0.04,0.14) yaw 0.14 up 0.87 speed 1.1 | foe (-0.18,-0.08,0.00) yaw 3.11 up 1.00 speed 1.2
1.5s you (-0.48,-0.02,0.16) yaw -0.12 up 0.82 speed 1.5 | foe (-0.32,-0.07,0.00) yaw 3.05 up 1.00 speed 1.5
1.6s you (-0.65,0.02,0.15) yaw -0.17 up 0.84 speed 1.7 | foe (-0.49,-0.04,0.00) yaw 2.95 up 1.00 speed 1.9
1.7s you (-0.83,0.07,0.15) yaw -0.23 up 0.85 speed 2.2 | foe (-0.68,0.00,0.00) yaw 2.88 up 1.00 speed 2.0
1.8s you (-1.03,0.13,0.15) yaw -0.33 up 0.85 speed 2.1 | foe (-0.88,0.07,-0.00) yaw 2.81 up 1.00 speed 2.0
1.9s you (-1.24,0.21,0.12) yaw -0.40 up 0.89 speed 2.3 | foe (-1.04,0.12,-0.00) yaw 2.80 up 1.00 speed 1.5
2.0s you (-1.45,0.29,0.03) yaw -0.44 up 0.88 speed 2.3 | foe (-1.16,0.16,0.00) yaw 2.78 up 1.00 speed 1.0
2.1s you (-1.63,0.38,-0.09) yaw -0.14 up 0.69 speed 1.9 | foe (-1.25,0.19,0.01) yaw 2.68 up 0.99 speed 0.8
2.2s you (-1.81,0.49,-0.28) yaw 0.80 up 0.33 speed 2.3 | foe (-1.32,0.22,0.00) yaw 2.58 up 1.00 speed 0.6

Fight 1 against Gemini 4: you won after 2.15 s
0.0s you (-0.66,-0.75,0.02) yaw 1.26 up 1.00 speed 0.0 | foe (0.66,0.75,0.02) yaw -1.98 up 1.00 speed 0.0
0.1s you (-0.66,-0.73,0.01) yaw 1.26 up 1.00 speed 0.5 | foe (0.66,0.74,0.00) yaw -2.00 up 1.00 speed 0.2
0.2s you (-0.62,-0.65,0.01) yaw 1.22 up 1.00 speed 1.0 | foe (0.63,0.71,0.00) yaw -2.11 up 1.00 speed 0.7
0.3s you (-0.57,-0.54,0.00) yaw 1.18 up 1.00 speed 1.5 | foe (0.56,0.65,0.00) yaw -2.21 up 1.00 speed 1.1
0.4s you (-0.50,-0.39,0.00) yaw 1.15 up 1.00 speed 1.7 | foe (0.47,0.55,-0.00) yaw -2.27 up 1.00 speed 1.4
0.5s you (-0.42,-0.24,-0.00) yaw 1.12 up 1.00 speed 1.7 | foe (0.37,0.45,-0.00) yaw -2.33 up 1.00 speed 1.5
0.6s you (-0.34,-0.09,0.00) yaw 1.08 up 1.00 speed 1.7 | foe (0.26,0.36,-0.00) yaw -2.43 up 1.00 speed 1.4
0.7s you (-0.27,0.03,0.00) yaw 0.97 up 1.00 speed 0.9 | foe (0.16,0.29,0.04) yaw -2.46 up 0.98 speed 0.4
0.8s you (-0.23,0.10,0.00) yaw 0.75 up 1.00 speed 1.1 | foe (0.17,0.28,0.11) yaw -2.32 up 0.91 speed 0.2
0.9s you (-0.13,0.17,0.02) yaw 0.70 up 1.00 speed 1.1 | foe (0.19,0.28,0.16) yaw -2.28 up 0.81 speed 0.4
1.0s you (-0.04,0.24,0.03) yaw 0.69 up 0.99 speed 1.1 | foe (0.23,0.33,0.21) yaw -2.35 up 0.67 speed 0.7
1.1s you (0.03,0.31,0.00) yaw 0.69 up 1.00 speed 1.1 | foe (0.28,0.38,0.22) yaw -2.47 up 0.63 speed 0.8
1.2s you (0.14,0.38,0.00) yaw 0.64 up 1.00 speed 1.4 | foe (0.35,0.44,0.23) yaw -2.52 up 0.57 speed 1.0
1.3s you (0.25,0.46,0.00) yaw 0.62 up 1.00 speed 1.5 | foe (0.45,0.51,0.26) yaw -2.52 up 0.44 speed 1.2
1.4s you (0.34,0.52,-0.00) yaw 0.60 up 1.00 speed 0.7 | foe (0.54,0.57,0.27) yaw -2.54 up 0.33 speed 0.7
1.5s you (0.40,0.56,0.00) yaw 0.60 up 1.00 speed 1.0 | foe (0.62,0.63,0.27) yaw -2.54 up 0.33 speed 1.3
1.6s you (0.50,0.62,0.01) yaw 0.58 up 1.00 speed 1.3 | foe (0.80,0.75,0.29) yaw 0.64 up -0.42 speed 2.8
1.7s you (0.63,0.70,0.03) yaw 0.56 up 0.99 speed 1.7 | foe (1.00,0.88,0.23) yaw 0.73 up -0.95 speed 2.1
1.8s you (0.78,0.79,0.01) yaw 0.56 up 1.00 speed 1.6 | foe (1.13,0.98,0.22) yaw 0.82 up -0.97 speed 1.8
1.9s you (0.89,0.87,0.01) yaw 0.58 up 1.00 speed 1.3 | foe (1.29,1.09,0.14) yaw 0.70 up -0.93 speed 1.9
2.0s you (0.98,0.93,-0.00) yaw 0.58 up 1.00 speed 0.7 | foe (1.43,1.19,0.01) yaw 0.60 up -0.73 speed 1.7
2.1s you (1.01,0.95,-0.00) yaw 0.58 up 1.00 speed 0.1 | foe (1.59,1.27,-0.14) yaw 0.36 up -0.92 speed 1.7

Work it out in your head. Do not run code or use any tools. Reply with the complete Python file for round 2 in a single ```python code block, then two sentences on what you changed and why. If the file breaks a rule you will be sent the error and may correct it, twice at most.
