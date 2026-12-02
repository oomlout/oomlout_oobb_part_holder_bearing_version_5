"""Concentric split holders. Bearing sizes run from the frame towards the axle."""
import math

import oomp_bom

# The through-hole must clear the smallest inscribed circle of the faceted
# printed spigot. The adjoining seat has 0.2 mm radial print allowance.
FACET_FACTOR = math.cos(math.pi / 50)
HUB_LIP_EXTENSION = 0.30


def dimensions(size):
    return oomp_bom.bearing(size)['dimensions']


def rotating_bands(sizes):
    bearings = [dimensions(size) for size in sizes]
    bands = []
    for i, bearing in enumerate(bearings):
        inner = bearings[i + 1]['outside']/2 + 0.2 if i + 1 < len(bearings) else 0
        outer = (bearing['bore']/2 - 0.15) * FACET_FACTOR
        bands.append((inner, outer))
    return bands


def clock_joins(radius, count, holes, width, height, head, web):
    """Clock an equally spaced pattern between the existing grid positions."""
    best_score = None
    best_positions = None
    for tick in range(3600 // count):
        angle = math.radians(tick / 10)
        positions = []
        for i in range(count):
            theta = angle + i * math.tau / count
            positions.append([round(radius*math.cos(theta), 5), round(radius*math.sin(theta), 5)])
        if any(abs(x) + head + web > width*7.5 or abs(y) + head + web > height*7.5
               for x, y in positions):
            continue
        gaps = [min(math.hypot(h['x']-x, h['y']-y) for x, y in positions) - head - h['radius']
                for h in holes]
        kept = [h for h, gap in zip(holes, gaps) if gap >= web]
        score = (len(kept), sum(h['radius_name'] == 'm6' for h in kept),
                 round(min(gaps, default=0), 5))
        if best_score is None or score > best_score:
            best_score, best_positions = score, positions
    if best_positions is None:
        raise ValueError('The joining circle does not fit within the plate')
    return best_positions


def plate(width, height, depth, sizes):
    import oobb
    import working_scad

    if len(sizes) < 2:
        raise ValueError('A nested plate needs at least two bearing sizes')
    bearings = [dimensions(size) for size in sizes]
    if min(width, height) * 15 < bearings[0]['outside'] + 4:
        raise ValueError('The outside bearing needs a retaining wall on the plate')
    if any(b['width'] + 3 > depth for b in bearings):
        raise ValueError('Each bearing needs a retaining lip on both faces')

    bands = rotating_bands(sizes)
    option = dict(width=width, height=height, depth=depth, bearing_size=sizes[0],
                  nested_bearings=list(sizes[1:]), extra='nested_' + '_'.join(sizes[1:]),
                  outer_joining_positions=[], inner_joining_positions=[])
    # Ask the production grid planner which through-holes fit before adding
    # any joins. Score screw angles against exactly those M6/M3 footprints.
    holes = working_scad.get_mounting_layout(**option)['holes']
    web = 0.3
    head = oobb.gv('screw_countersunk_radius_m3', '3dpr')
    nut = oobb.gv('nut_radius_m3', '3dpr')
    shank = oobb.gv('hole_radius_m3', '3dpr')
    outer_radius = bearings[0]['outside']/2 + 0.2 + nut + web
    option['outer_joining_positions'] = clock_joins(
        outer_radius, 4, [h for h in holes if h['region'] == 'perimeter'], width, height, head, web)

    joins = []
    for i, (bearing, (inner, outer)) in enumerate(zip(bearings, bands)):
        bore = bearing['bore'] / 2
        lip = ((bore + bearing['outside']/2 - 1) / 2) * FACET_FACTOR
        if i + 1 < len(bearings):
            # The recessed nut can reach the outer bearing's axial envelope.
            radius = min(outer - nut - web, lip - head - web)
            if radius - nut - web < inner:
                raise ValueError(f'Insufficient carrier width between {sizes[i]} and {sizes[i + 1]}')
        else:
            # Only the shank can enter the narrow spigot when the nut floor
            # (including the bridge layers) is above the bearing pocket.
            screw_length = 12 if depth == 15 else depth
            nut_floor = screw_length/2 - oobb.gv('nut_depth_m3', '3dpr') - 0.6
            envelope = shank if nut_floor > bearing['width']/2 + 0.08 else nut
            radius = min(outer - envelope - web, lip + HUB_LIP_EXTENSION*FACET_FACTOR - head - web)
            if radius < oobb.gv('hole_radius_m6', '3dpr') + head + web:
                raise ValueError(f'{sizes[i]} has too little room for the M6 axle and M3 joins')
        member_holes = [h for h in holes if inner <= math.hypot(h['x'], h['y']) <= outer]
        joins.extend(clock_joins(radius, 2, member_holes, width, height, head, web))
    option['inner_joining_positions'] = joins
    return option
