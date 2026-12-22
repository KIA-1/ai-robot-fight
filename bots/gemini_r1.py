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
