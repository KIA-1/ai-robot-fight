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
