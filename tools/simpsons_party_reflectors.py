"""Replay the photograph measurements of the aimable #555 reflector lamps.

The cameras are fixed 3x4 matrices solved from the printed playfield; this checks
what follows from them, not the solving itself.
"""
import math

from simpsons_party_photogrammetry import triangulate


FORMAT = 'simpsons-party-reflector-photographs-v1'


def on_plane(matrix, pixel, height):
    """Where the line of sight through a pixel meets the plane this far above the playfield."""
    u, v = pixel
    rows = []
    for axis, coordinate in ((0, u), (1, v)):
        line = [coordinate * matrix[2][i] - matrix[axis][i] for i in range(4)]
        rows.append((line[0], line[1], line[2] * height - line[3]))
    (a, b, c), (d, e, f) = rows
    determinant = a * e - b * d
    if abs(determinant) < 1e-9:
        raise ValueError('line of sight parallel to the playfield')
    return [(c * e - b * f) / determinant, (a * f - c * d) / determinant]


def _normalized(point, bounds):
    return [round(point[i] / bounds[i], 3) for i in (0, 1)]


def measure(record, evidence):
    """Triangulate a reflector's points and return them with the lamp's place."""
    cameras = [{'photo': key, 'world_to_image_matrix': camera['world_to_image_matrix']}
               for key, camera in evidence['cameras'].items()]
    points, residuals = {}, {}
    for name, readings in record['readings'].items():
        points[name], errors = triangulate(cameras, readings, evidence['image_size'])
        residuals[name] = max(error['residual_px'] for error in errors)
    lamp = record['lamp']
    start, end = points[lamp['from']], points[lamp['toward']]
    length = math.dist(start, end)
    places = [[a + (b - a) / length * distance for a, b in zip(start, end)] for distance in lamp['distance']]
    bounds = evidence['table_bounds']
    xy = [_normalized(place, bounds) for place in places]
    return {
        'points': {name: [round(value, 1) for value in point] for name, point in points.items()},
        'largest_residual_px': {name: round(value, 1) for name, value in residuals.items()},
        'lamp_xy': xy,
        'offset': [round(math.dist(place, record['recorded_xy']), 3) for place in xy],
    }


def views(record, evidence):
    """Places of points that only one photograph of a machine shows, at assumed heights."""
    result = []
    for view in record.get('single_views', ()):
        matrix = evidence['cameras'][view['photo']]['world_to_image_matrix']
        result.append([_normalized(on_plane(matrix, view['pixel'], height), evidence['table_bounds'])
                       for height in view['heights']])
    return result


def verify(evidence):
    if evidence.get('format') != FORMAT:
        raise ValueError('unexpected evidence format')
    for record in evidence['records']:
        if 'readings' not in record:
            continue  # measured in another seed
        if measure(record, evidence) != record['measured']:
            raise ValueError(f"{record['placement']}: replay differs from the recorded measurement")
        if views(record, evidence) != [view['xy'] for view in record.get('single_views', ())]:
            raise ValueError(f"{record['placement']}: single views differ from the recorded places")
