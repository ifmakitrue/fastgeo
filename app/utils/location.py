from app.models.address import Address
from app.utils.haversine import haversine


def get_addresses_within_range(
    center_lat: float,
    center_lon: float,
    radius_km: float,
    db_addresses: list[Address],
):
    results = []

    for address in db_addresses:
        distance = haversine(
            center_lat,
            center_lon,
            address.latitude,
            address.longitude,
        )

        if distance <= radius_km:
            results.append({
                'id': address.id,
                'name': address.name,
                'latitude': address.latitude,
                'longitude': address.longitude,
                'distance_km': round(distance, 3),
            })
    
    results.sort(key=lambda x: x['distance_km'])

    return results
