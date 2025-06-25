import os
import csv
import json
def load_csv(file_path):
    with open(file_path, mode='r', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        points = []
        for row in reader:
            long = float(row['long'])
            lat = float(row['lat'])
            type_ = row['type']
            modifier = row['modifier']
            points.append((long, lat, type_, modifier))
        return points
def generate_mapbox_output(points, start_index=0):
    routes = {
        "routes": [{
            "legs": [{
                "annotation": {
                    "maxspeed": [{"unknown": True}] * len(points[start_index:])
                },
                "steps": []
            }]
        }]
    }

    for i in range(start_index, len(points) - 1):
        current = points[i]
        next_point = points[i + 1]

        step = {
            "bannerInstructions": [{
                "primary": {
                    "type": "turn",
                    "modifier": current[3],  # modifier
                    "text": f"Turn {current[3]}"
                },
                "distanceAlongGeometry": calculate_distance(current, next_point)
            }],
            "speedLimitSign": "vienna",
            "duration_typical": 0,  # placeholder
            "duration": 0,  # placeholder
            "distance": calculate_distance(current, next_point),
            "geometry": {
                "coordinates": [
                    [current[0], current[1]],
                    [next_point[0], next_point[1]]
                ]
            }
        }

        routes["routes"][0]["legs"][0]["steps"].append(step)

    # Add the last step for arrival
    arrival_step = {
        "bannerInstructions": [{
            "primary": {
                "type": "arrive",
                "modifier": "right",
                "text": "Your destination will be on the right"
            },
            "distanceAlongGeometry": 0  # placeholder
        }],
        "speedLimitSign": "vienna",
        "duration_typical": 0,  # placeholder
        "duration": 0,  # placeholder
        "distance": 0,  # placeholder
        "geometry": {
            "coordinates": [
                [points[-1][0], points[-1][1]],
                [points[-1][0], points[-1][1]]
            ]
        }
    }

    routes["routes"][0]["legs"][0]["steps"].append(arrival_step)

    return json.dumps(routes, ensure_ascii=False, indent=2)
def calculate_distance(point1, point2):
    # Placeholder for distance calculation; in a real implementation, use haversine or another method
    return 0  # Replace with actual distance calculation logic
if __name__ == "__main__":
    if os.getenv('LOADCSVMAP') == 'TRUE':
        csv_file_path = 'path_to_your_file.csv'  # CSVファイルのパスを指定してください
        points = load_csv(csv_file_path)

        # 自車位置以降の出力を生成
        output = generate_mapbox_output(points)
        print(output)
