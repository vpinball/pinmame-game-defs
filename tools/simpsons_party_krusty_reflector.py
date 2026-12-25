"""Measure the #555 reflector lamp beside the Krusty target on photographs of two machines.

``krusty-reflector-cameras.json`` is a photo camera seed: every photograph is solved from patches of the printed
playfield, and two readers read the reflector's holder on it. The first machine's photographs are crossed; the
second machine is shown by one photograph, so its points are taken at the heights found on the first.
"""
import functools
import json
import math

import photo_camera_stability
import photo_cameras


def _seed(evidence, objects):
    first = evidence['machines']['first']
    parts = {name: {'object': f'place:{name}', 'reads': {key: name for key in first if name in evidence['photos'][key]['reads']}}
             for name in evidence['points']}
    # The limit is this module's to apply; the solver must not stop before the figures are known.
    seed = {key: evidence[key] for key in ('format', 'version', 'machine_id', 'bounds', 'levels', 'pixel_limit', 'photos')}
    sight = {**evidence['artwork'], **{f'place:{name}': tuple(point) for name, point in objects.items()}}
    return {**seed, 'limit': 1, 'parts': parts}, sight


@functools.lru_cache(maxsize=4)
def _measured(text):
    evidence = json.loads(text)
    result = photo_cameras.evaluate(*_seed(evidence, evidence['points']))
    points = {name: {key: item[key] for key in ('x', 'y', 'height', 'photos', 'largest_pixels', 'offset')} for name, item in result['parts'].items()}
    wrong = [name for name, item in points.items() if item['offset'] > .001]
    if wrong:
        raise ValueError(f'the photographs put {wrong} elsewhere than recorded')
    bounds = tuple(evidence['bounds'])
    second = {}
    for key in evidence['machines']['second']:
        photo = evidence['photos'][key]
        size = (photo['image']['width'], photo['image']['height'])
        controls = [(tuple(photo['reads'][read]), [evidence['artwork'][name][0] * bounds[0], evidence['artwork'][name][1] * bounds[1], 0.0])
                    for read, name in photo['controls'].items()]
        camera = photo_cameras.solve_camera(photo['start'], size, controls)
        for name in points:
            reads = [tuple(photo[reader][name]) for reader in ('reads', 'second_reads') if name in photo[reader]]
            seen = [photo_cameras.locate_level(camera, size, read, points[name]['height'], bounds)[:2] for read in reads]
            if seen:
                offsets = [math.dist(place, (points[name]['x'], points[name]['y'])) for place in seen]
                second[name] = {'x': round(seen[0][0], 3), 'y': round(seen[0][1], 3), 'offset': round(max(offsets), 3)}
    behind, before = (points[name] for name in evidence['lamp_between'])
    lamp = [round((behind[axis] + before[axis]) / 2, 3) for axis in ('x', 'y')]
    half = round(math.dist((behind['x'], behind['y']), (before['x'], before['y'])) / 2, 3)
    return json.dumps({'points': points, 'second_machine': second, 'lamp_xy': lamp, 'half_distance': half})


def measure(evidence):
    """The points on both machines and the lamp's place, midway between the reflector's collar and the globe."""
    return json.loads(_measured(json.dumps(evidence, sort_keys=True)))


def stability(evidence):
    """How far each point moves with the readers' reads and every lens that the controls allow."""
    spread = photo_camera_stability.spreads(*_seed(evidence, evidence['points']))
    return {name: {key: item[key] for key in ('worst', 'mixed', 'read_twice')} for name, item in spread['parts'].items()}


def verify(evidence):
    """Refuse a place that the seed's allowance no longer covers."""
    found, moved = measure(evidence), stability(evidence)
    if moved != evidence['stability']:
        raise ValueError('the lenses move the points otherwise than recorded')
    total = found['half_distance'] + max(item['offset'] for item in found['second_machine'].values()) + max(moved[name]['worst'] for name in evidence['lamp_between'])
    if total > evidence['limit']:
        raise ValueError(f'the allowance of {evidence["limit"]} does not cover {total:.3f}')
    return found
