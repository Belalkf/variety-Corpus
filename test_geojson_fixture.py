import json
from pathlib import Path


SAMPLE = Path(__file__).parent / 'samples/structure/fictional-field-map.geojson'


def area(ring):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(ring, ring[1:])) / 2


def test_fictional_geojson_geometry_and_properties():
    data = json.loads(SAMPLE.read_text(encoding='utf-8'))
    assert data['type'] == 'FeatureCollection'
    features = data['features']
    assert all(feature['type'] == 'Feature' for feature in features)
    assert len({feature['id'] for feature in features}) == 4
    assert [feature['geometry']['type'] if feature['geometry'] else None for feature in features] == [
        'Point', 'LineString', 'Polygon', None,
    ]
    assert features[0]['properties']['name'] == 'محطة تجريبية'
    assert len(features[1]['geometry']['coordinates']) >= 2
    exterior, hole = features[2]['geometry']['coordinates']
    assert all(len(ring) >= 4 and ring[0] == ring[-1] for ring in (exterior, hole))
    assert area(exterior) > 0 and area(hole) < 0
    assert all(-180 <= lon <= 180 and -90 <= lat <= 90 for ring in (exterior, hole) for lon, lat in ring)
