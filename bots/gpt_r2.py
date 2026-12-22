import math

NAME = "Acid Adder II"

MESHES = {}
MOTORS = []
_parts = []

# Black enamel, radioactive green, amber eyes and ivory fangs.
BLACK = "0.022 0.028 0.038 1"
DARK = "0.045 0.085 0.070 1"
GREEN = "0.40 0.92 0.018 1"
LIME = "0.78 1.0 0.065 1"
GOLD = "1.0 0.49 0.018 1"
IVORY = "0.99 0.975 0.82 1"
RED = "1.0 0.025 0.075 1"
STEEL = "0.31 0.37 0.41 1"
TIRE = "0.018 0.020 0.026 1"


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


# Most of the mass sits just 23 mm above the table.
_parts.append(
    '<geom type="box" pos="0.002 0 0.023" '
    'size="0.138 0.124 0.016" mass="8.57" '
    'rgba="0.038 0.047 0.055 1"/>'
)

core = []
for s in (-1, 1):
    core.extend([
        (-0.223, s * 0.118, 0.036),
        (-0.177, s * 0.113, 0.115),
        (0.050, s * 0.125, 0.136),
        (0.143, s * 0.127, 0.084),
        (0.154, s * 0.130, 0.034),
        (0.120, s * 0.124, 0.017),
    ])
_mesh("core", core, DARK, 0.260)

# Rear wedge and low side armor protect the rubber wheels.
tail = []
for s in (-1, 1):
    tail.extend([
        (-0.295, s * 0.265, 0.005),
        (-0.211, s * 0.287, 0.018),
        (-0.208, s * 0.270, 0.089),
        (-0.226, s * 0.224, 0.102),
    ])
_mesh("tailguard", tail, GREEN, 0.180)

for side, s in (("l", 1), ("r", -1)):
    skirt = []
    for x in (-0.220, 0.145):
        skirt.extend([
            (x, s * 0.298, 0.0055),
            (x, s * 0.271, 0.013),
            (x, s * 0.268, 0.047),
            (x, s * 0.286, 0.038),
        ])
    _mesh("skirt" + side, skirt, GREEN, 0.075)

# Steep fixed pushing face behind the three articulated blades.
mask = []
for s in (-1, 1):
    mask.extend([
        (0.184, s * 0.293, 0.032),
        (0.163, s * 0.293, 0.032),
        (0.106, s * 0.249, 0.147),
        (0.089, s * 0.249, 0.147),
    ])
_mesh("mask", mask, BLACK, 0.245)


def _roof(x, y):
    return 0.155 - 0.105 * abs(y)


def _face(x, y):
    return 0.032 + (0.184 - x) * (0.115 / 0.078)


# The roof stays below the tops of the wheels.
crown = []
for s in (-1, 1):
    for x, y in [
        (0.106, 0.249),
        (-0.070, 0.266),
        (-0.171, 0.191),
        (-0.216, 0.073),
    ]:
        crown.append((x, s * y, 0.105))
        crown.append((x, s * y, _roof(x, y)))

crown.extend([
    (0.106, 0.0, 0.155),
    (-0.216, 0.0, 0.155),
    (0.106, 0.0, 0.105),
    (-0.216, 0.0, 0.105),
])
_mesh("crown", crown, BLACK, 0.240)

# Angular scales and slit-pupil eyes.
for side, s in (("l", 1), ("r", -1)):

    def _mirror(poly):
        return [(x, s * y) for x, y in poly]

    _paint("cheek" + side, _mirror([
        (0.102, 0.236),
        (0.102, 0.064),
        (0.054, 0.027),
        (-0.119, 0.073),
        (-0.157, 0.172),
        (-0.061, 0.252),
    ]), _roof, GREEN)

    _paint("socket" + side, _mirror([
        (0.092, 0.079),
        (0.050, 0.174),
        (-0.026, 0.202),
        (-0.066, 0.162),
        (-0.004, 0.087),
    ]), _roof, BLACK, 1)

    _paint("eye" + side, _mirror([
        (0.075, 0.090),
        (0.037, 0.160),
        (-0.020, 0.183),
        (-0.043, 0.155),
        (0.003, 0.100),
    ]), _roof, GOLD, 2)

    _paint("pupil" + side, _mirror([
        (0.048, 0.119),
        (0.015, 0.145),
        (-0.024, 0.165),
        (0.006, 0.127),
    ]), _roof, BLACK, 3)

    _paint("glint" + side, _mirror([
        (0.039, 0.143),
        (0.028, 0.156),
        (0.018, 0.150),
        (0.030, 0.136),
    ]), _roof, IVORY, 3)

    _paint("brow" + side, _mirror([
        (0.097, 0.050),
        (0.091, 0.078),
        (0.004, 0.093),
        (-0.023, 0.087),
    ]), _roof, LIME, 2)

    _paint("scalea" + side, _mirror([
        (-0.034, 0.006),
        (-0.108, 0.062),
        (-0.132, 0.068),
        (-0.067, 0.006),
    ]), _roof, LIME, 1)

    _paint("scaleb" + side, _mirror([
        (-0.108, 0.006),
        (-0.166, 0.055),
        (-0.190, 0.060),
        (-0.139, 0.006),
    ]), _roof, GREEN, 1)

    _paint("jaw" + side, _mirror([
        (0.109, 0.242),
        (0.109, 0.185),
        (0.181, 0.218),
        (0.181, 0.285),
    ]), _face, GREEN)

    _paint("upperfang" + side, _mirror([
        (0.113, 0.105),
        (0.113, 0.180),
        (0.181, 0.162),
        (0.181, 0.121),
    ]), _face, IVORY)

    _paint("nostril" + side, _mirror([
        (0.116, 0.022),
        (0.116, 0.068),
        (0.135, 0.054),
        (0.138, 0.029),
    ]), _face, GREEN)


# Four spherical rubber tires.
# The short wheelbase permits fast skid steering.
for side, s in (("l", 1), ("r", -1)):
    for axle, x in (("f", 0.062), ("b", -0.126)):
        joint = side + axle
        _parts.append(
            '<body name="wheel_%s" pos="%s">'
            '<joint name="%s" axis="0 1 0" damping="0.007"/>'
            '<geom type="sphere" size="0.080" mass="0.510" '
            'material="rubber" rgba="%s"/>'
            % (joint, _vec((x, s * 0.212, 0.080)), joint, TIRE)
        )

        _disc((0, s * 0.071, 0), 0.037, 0.003, GREEN)
        _disc((0, s * 0.075, 0), 0.0305, 0.002, BLACK)
        _disc((0, s * 0.078, 0), 0.013, 0.002, GOLD)

        for k in range(3):
            a = k * 2.0 * math.pi / 3.0
            _disc(
                (0.022 * math.cos(a), s * 0.078,
                 0.022 * math.sin(a)),
                0.0036, 0.0015, STEEL
            )

        _parts.append("</body>")
        MOTORS.append({"joint": joint, "torque": 9.0})


# Three independently suspended knife edges.
# The first 68 mm provide a particularly shallow approach.
# A second, steeper surface transfers the opponent onto the mask.

def _blade_top(x, y):
    return 0.00004 + (0.2992 - x) * (0.00916 / 0.1422)


def _ramp_top(x, y):
    return 0.0043 + (0.231 - x) * (0.0577 / 0.074)


_BLADES = (
    ("l", 0.1020, 0.2985, 0.20025),
    ("c", -0.1007, 0.1007, 0.0),
    ("r", -0.2985, -0.1020, -0.20025),
)

for side, lo, hi, mid in _BLADES:
    joint = "fang_" + side

    _parts.append(
        '<body name="blade_%s" pos="0 0 0">'
        '<joint name="%s" axis="0 1 0" pos="0.157 0 0.064" '
        'range="-1.34 0.14" damping="0.32"/>'
        % (side, joint)
    )

    _prism("edge" + side, [
        (0.2992, 0.00004),
        (0.1570, 0.00370),
        (0.1570, 0.00920),
    ], lo, hi, STEEL, 0.080)

    _prism("ramp" + side, [
        (0.231, 0.0043),
        (0.157, 0.0085),
        (0.157, 0.0620),
    ], lo, hi, BLACK, 0.020)

    if side != "c":
        s = 1 if side == "l" else -1

        def _mirror(poly):
            return [(x, s * y) for x, y in poly]

        _paint("fangbase" + side, _mirror([
            (0.159, 0.116),
            (0.159, 0.169),
            (0.229, 0.155),
            (0.229, 0.127),
        ]), _ramp_top, IVORY)

        _paint("fangtip" + side, _mirror([
            (0.232, 0.127),
            (0.232, 0.155),
            (0.291, 0.140),
        ]), _blade_top, IVORY)

        _paint("bladegreen" + side, _mirror([
            (0.159, 0.211),
            (0.159, 0.294),
            (0.229, 0.294),
            (0.229, 0.259),
        ]), _ramp_top, GREEN)

        _paint("bladestripe" + side, _mirror([
            (0.232, 0.259),
            (0.232, 0.294),
            (0.289, 0.294),
        ]), _blade_top, LIME)

    else:
        for label, s in (("l", 1), ("r", -1)):
            _paint("tonguebase" + label, [
                (0.159, s * 0.002),
                (0.159, s * 0.022),
                (0.229, s * 0.024),
                (0.229, s * 0.004),
            ], _ramp_top, RED)

            _paint("tonguetip" + label, [
                (0.232, s * 0.004),
                (0.232, s * 0.024),
                (0.289, s * 0.061),
            ], _blade_top, RED)

    _parts.append("</body>")
    MOTORS.append({"joint": joint, "torque": 8.0})

XML = "\n".join(_parts)

# Total physical mass: 11.985 kg
# Total motor torque: 60 Nm
# Motor order: LF, LR, RF, RR, left, center, right blade.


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
_stall = 0.0
_probe_ready = 0.0
_probe_until = -1.0


def control(t, me, foe, arena):
    global _last_t, _lift_until, _escape_until, _escape_ready
    global _returning, _turn_side, _stall, _probe_ready, _probe_until

    if t <= _last_t:
        _lift_until = -1.0
        _escape_until = -1.0
        _escape_ready = 0.0
        _returning = False
        _turn_side = 1.0
        _stall = 0.0
        _probe_ready = 0.0
        _probe_until = -1.0

    _last_t = t

    x, y, z = me["pos"]
    vx, vy, vz = me["vel"]
    fx, fy, fz = foe["pos"]
    fvx, fvy, fvz = foe["vel"]

    R = me["R"]
    FR = foe["R"]
    joints = me["joints"]

    up = me["up"]
    foe_up = foe["up"]
    spin = me["spin"][2]
    orientation = 1.0 if up >= 0.0 else -1.0

    yaw = math.atan2(R[1][0], R[0][0])
    c = math.cos(yaw)
    s = math.sin(yaw)

    dx = fx - x
    dy = fy - y
    d = max(0.001, math.hypot(dx, dy))
    r = math.hypot(x, y)
    foe_r = math.hypot(fx, fy)
    speed = math.hypot(vx, vy)

    forward = vx * c + vy * s
    sideways = -vx * s + vy * c
    along = x * c + y * s
    across = -x * s + y * c

    local_x = dx * c + dy * s
    local_y = -dx * s + dy * c
    ahead = local_x / d
    cross = local_y / d
    bearing = math.atan2(local_y, local_x)

    closing = (
        (vx - fvx) * dx + (vy - fvy) * dy
    ) / d

    los_rate = (
        dx * (fvy - vy) - dy * (fvx - vx)
    ) / max(0.12, d * d)

    radius = arena["radius"]
    next_radius = arena["next_radius"]
    shrink = arena["shrinks_in"]

    # Plan braking against the upcoming table size.
    effective = radius
    if (next_radius is not None and shrink is not None
            and 0.0 < next_radius < radius):
        effective = min(
            radius,
            next_radius + 1.25 * max(0.0, shrink - 0.39)
        )

    safe = max(0.205, effective - 0.285)
    radial_speed = (x * vx + y * vy) / max(0.03, r)

    lateral_prediction = across + 0.14 * sideways
    chord = math.sqrt(max(
        0.0, safe * safe - lateral_prediction * lateral_prediction
    ))
    room_forward = max(0.0, chord - along)
    room_reverse = max(0.0, chord + along)

    def speed_limit(room):
        return min(3.93, math.sqrt(0.16 + 14.0 * room) - 0.4)

    vmax = speed_limit(room_forward)
    vback = speed_limit(room_reverse)

    # Estimate pitch and the height of each facing edge.
    pitch = math.asin(_clip(R[2][0]))

    floor_z = z
    if orientation < 0.0:
        floor_z += 0.160 * up

    our_edge = floor_z + 0.245 * R[2][0]

    foe_slope = (
        FR[0][2] * dx + FR[1][2] * dy
    ) / (d * max(0.45, foe_up))

    foe_edge = fz + 0.215 * _clip(foe_slope, -0.7, 0.7)

    # Measure each actual tip in world coordinates.
    # A blade forced up can be distinguished from a lifting chassis.
    tip_heights = []
    for side, lo, hi, mid in _BLADES:
        angle, rate = joints["fang_" + side]
        ca = math.cos(angle)
        sa = math.sin(angle)
        tx = 0.157 + 0.1422 * ca - 0.06396 * sa
        tz = 0.064 - 0.1422 * sa - 0.06396 * ca
        tip_heights.append(
            z + tx * R[2][0] + mid * R[2][1] + tz * R[2][2]
        )

    grounded = sum(h < 0.0045 for h in tip_heights)
    engaged = d < 0.590 and ahead > 0.76
    foe_gone = fz < -0.090

    # A successful penetration calls for a controlled lift.
    winning_underneath = (
        engaged and up > 0.82
        and our_edge < 0.022
        and fz > -0.025
        and (
            (foe_edge > 0.019 and d < 0.545)
            or (fz > 0.022 and d < 0.565)
            or (foe_up < 0.65 and d < 0.46)
            or (d < 0.405 and ahead > 0.90
                and grounded >= 2 and our_edge < 0.010)
        )
    )

    if winning_underneath:
        _lift_until = t + 0.205

    if d > 0.65 or ahead < 0.54 or fz < -0.045:
        _lift_until = -1.0
        _probe_until = -1.0

    # Detect a prolonged edge-to-edge stalemate.
    if (engaged and up > 0.94 and foe_up > 0.90
            and abs(closing) < 0.22 and abs(forward) < 0.50
            and our_edge < 0.015 and t >= _lift_until):
        _stall += 0.01
    else:
        _stall = max(0.0, _stall - 0.025)

    if (_stall > 0.27 and grounded >= 2
            and t >= _probe_ready and d < 0.545):
        _probe_until = t + 0.125
        _probe_ready = t + 0.60
        _stall = 0.0

    # Break contact early if a rival has slipped underneath.
    losing_wedge = (
        our_edge > 0.038
        and foe_edge < 0.017 and fz < 0.025
        and (vz > -0.10 or our_edge > 0.065)
    )

    if (t >= _escape_ready and engaged and t > 0.28
            and up > 0.58 and foe_up > 0.75
            and losing_wedge
            and room_reverse > 0.34 and r < safe
            and t < 48.0):
        _escape_until = t + 0.215
        _escape_ready = t + 0.78
        _lift_until = -1.0
        _probe_until = -1.0

    escaping = t < _escape_until

    if escaping and d > 0.76 and our_edge < 0.016:
        _escape_until = -1.0
        escaping = False

    # Boundary recovery with hysteresis.
    if r > safe + 0.045 or (
            r > safe - 0.04 and radial_speed > 0.75):
        _returning = True
    elif r < max(0.065, safe - 0.15):
        _returning = False

    endgame = t > 48.35
    center_mode = _returning or endgame or foe_gone

    # Predict interception while retaining a direct line of attack.
    lead = _clip((d - 0.48) * 0.19, 0.0, 0.235)
    target_x = dx + lead * fvx - 0.42 * lead * vx
    target_y = dy + lead * fvy - 0.42 * lead * vy

    carrying = (
        d < 0.34 and fz > 0.065
        and up > 0.80 and ahead > 0.36
    )

    if carrying:
        # Aim through the elevated opponent's approximate center of mass.
        target_x += 0.075 * FR[0][2]
        target_y += 0.075 * FR[1][2]

    target_bearing = _wrap(math.atan2(target_y, target_x) - yaw)
    target_bearing = _wrap(
        bearing + _clip(_wrap(target_bearing - bearing), -0.38, 0.38)
    )

    error = target_bearing
    feed = _clip(0.62 * los_rate, -2.6, 2.6)

    if abs(error) < 2.85:
        if abs(error) > 0.05:
            _turn_side = 1.0 if error > 0.0 else -1.0
    else:
        error = _turn_side * abs(error)

    alignment = _clip(
        (math.cos(error) - 0.28) / 0.72, 0.0, 1.0
    )
    wanted = 3.93 * alignment

    if engaged and ahead > 0.88:
        wanted = 3.93

    if carrying:
        # Preserve acceleration when the opponent is perched on the roof.
        error = _clip(error, -0.44, 0.44)
        feed *= 0.35
        wanted = 3.85

    if escaping:
        wanted = -3.0
        error = bearing
        feed = 0.0

    if center_mode:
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

        if r < 0.105:
            error = bearing
            feed = 0.0
            wanted = _clip(-5.0 * along, -0.55, 0.55)

        if engaged and ahead > 0.86 and along < -0.035:
            error = bearing
            feed = 0.35 * _clip(los_rate, -3.0, 3.0)
            wanted = min(3.8, max(0.8, 5.0 * r))

    wanted = _clip(wanted, -vback, vmax)

    # Dynamically predict where the chassis will stop.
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
    desired_spin = _clip(9.4 * error + feed, -6.5, 6.5)
    turn = _clip(
        0.245 * (desired_spin - spin)
        + 0.155 * _clip(error / 0.16)
    )

    if carrying and not center_mode:
        turn = _clip(turn, -0.46, 0.46)

    if danger and abs(forward) > 0.6:
        turn = _clip(turn, -0.28, 0.28)
    elif abs(forward) > 1.2 and wanted * forward < 0.0:
        turn = _clip(turn, -0.48, 0.48)

    thrust = _clip(1.35 * (wanted - forward))
    drive = thrust * (1.0 - abs(turn))

    # Reversed wheel rotation and swapped steering when inverted.
    left = drive - orientation * turn
    right = drive + orientation * turn

    def wheel_command(request, ground_speed):
        if abs(request) < 0.002:
            return 0.0
        sign = 1.0 if request > 0.0 else -1.0
        fade = max(0.38, 1.0 - sign * ground_speed / 4.0)
        scale = 0.45 + 0.46 * abs(request) ** 4
        return orientation * _clip(request * scale / fade)

    left_cmd = wheel_command(
        left, forward - orientation * 0.212 * spin
    )
    right_cmd = wheel_command(
        right, forward + orientation * 0.212 * spin
    )

    lifting = t < _lift_until and not escaping
    probing = t < _probe_until and not escaping

    # Estimate contact time to preload the blades during impact.
    imminent = (
        ahead > 0.68 and d < 0.94
        and (d < 0.73 or (d - 0.60) / max(0.1, closing) < 0.095)
    )

    def blade_command(index, side, mid):
        angle, rate = joints["fang_" + side]
        height = tip_heights[index]

        if orientation < 0.0:
            # Swing the same knives down to the inverted floor.
            if angle > -0.99:
                return _clip(
                    1.8 * (-1.105 - angle) - 0.012 * rate,
                    -0.85, 0.15
                )

            if engaged and fz > 0.035 and d < 0.48:
                return _clip(
                    1.8 * (-0.82 - angle) - 0.012 * rate,
                    -0.12, 0.80
                )

            return _clip(-0.095 - 0.005 * rate, -0.25, 0.12)

        if lifting:
            target = _clip(pitch - 0.345, -0.445, -0.17)
            force = 2.65 * (target - angle) - 0.012 * rate

            # Concentrate lift on the side carrying the opponent.
            if mid * local_y > 0.009:
                force -= 0.085

            return _clip(force, -1.0, 0.22)

        if probing and side == "c":
            # Test a stalemate with the middle knife.
            # The two outer edges remain planted.
            target = _clip(pitch - 0.205, -0.30, -0.10)
            return _clip(
                2.35 * (target - angle) - 0.012 * rate,
                -0.78, 0.15
            )

        if escaping:
            return _clip(0.015 - 0.006 * rate, -0.10, 0.10)

        pressure = 0.024

        if imminent:
            pressure = 0.135 if side == "c" else 0.122
        elif engaged:
            pressure = 0.088
        elif d < 1.05 and ahead > 0.65:
            pressure = 0.060

        # Individually correct a bouncing or displaced knife.
        if height > 0.004 and our_edge < 0.025:
            pressure += min(0.16, 4.5 * height)

        # Avoid levering the drive wheels off the table.
        if angle > 0.079:
            pressure *= 0.32

        if our_edge > 0.035:
            pressure = 0.012

        if t < 0.045:
            pressure = 0.012

        return _clip(pressure - 0.005 * rate, -0.10, 0.34)

    blade_cmds = [
        blade_command(i, side, mid)
        for i, (side, lo, hi, mid) in enumerate(_BLADES)
    ]

    # Rock off a side wall if balanced vertically.
    if abs(up) < 0.24:
        rock = 1.0 if math.sin(17.0 * t) >= 0.0 else -1.0
        return [
            rock, rock, -rock, -rock,
            -rock, -rock, -rock
        ]

    return [
        float(left_cmd), float(left_cmd),
        float(right_cmd), float(right_cmd),
        float(blade_cmds[0]),
        float(blade_cmds[1]),
        float(blade_cmds[2])
    ]
