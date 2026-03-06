from openroute_service import get_route_distance_duration

start = (8.681495, 49.41461)
end = (8.687872, 49.420318)

result = get_route_distance_duration(start, end)

print("Distance:", result["distance_km"], "km")
print("Duration:", result["duration_min"], "minutes")