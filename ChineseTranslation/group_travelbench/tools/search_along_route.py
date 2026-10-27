"""
Search along route tool for GroupTravelbench.
"""
import json
from typing import Optional
from ..core.tools import SandboxBaseTool
from .get_adcode import validate_city_name


class SearchAlongRoute(SandboxBaseTool):
    """Search along route tool with sandbox caching support."""

    def __init__(self, cache_dir: Optional[str] = None):
        input_schema = {
            "type": "object",
            "properties": {
                "origin": {
                    "description": "Origin: coordinates (longitude,latitude) or a place name.",
                    "type": "string"
                },
                "destination": {
                    "description": "Destination: coordinates (longitude,latitude) or a place name.",
                    "type": "string"
                },
                "keywords": {
                    "description": "Search keywords, e.g. \"Gas Station\", \"Restaurant\", \"Service Area\".",
                    "type": "string"
                },
                "mode": {
                    "default": "driving",
                    "description": "Transport mode: driving (default)/walking/bicycling.",
                    "type": "string"
                },
                "city": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "City name; recommended when a place name is given as input."
                },
                "route_range": {
                    "default": 500,
                    "description": "Search width along the route (meters); default 500, maximum 3000.",
                    "type": "integer"
                },
                "route_index": {
                    "default": 1,
                    "description": "Route number (starting from 1); default 1.",
                    "type": "integer"
                },
                "poi_limit": {
                    "default": 20,
                    "description": "Maximum number of POIs returned; default 20, maximum 50.",
                    "type": "integer"
                }
            },
            "required": [
                "origin",
                "destination",
                "keywords"
            ]
        }

        super().__init__(
            name="search_along_route",
            description='Search POIs along a route (Gas Station/Restaurant/Service Area, etc.). Use when looking for food or fuel on the way.',
            input_schema=input_schema,
            cache_dir=cache_dir
        )

    def _validate_parameters(self, params: str) -> str:
        """Validate parameters."""
        try:
            params_dict = json.loads(params)
        except json.JSONDecodeError as e:
            return json.dumps({"error": f"Failed to parse parameters: {str(e)}"}, ensure_ascii=False)

        if not isinstance(params_dict, dict):
            return json.dumps({"error": "Parameters must be a JSON object"}, ensure_ascii=False)

        schema_properties = self.input_schema.get("properties", {})
        required_params = self.input_schema.get("required", [])

        # Reject unknown parameters
        for param_name in params_dict.keys():
            if param_name not in schema_properties:
                return json.dumps({"error": f"Unknown parameter: '{param_name}'. Allowed parameters: {list(schema_properties.keys())}"}, ensure_ascii=False)

        # Check that all required parameters are present
        for required_param in required_params:
            if required_param not in params_dict:
                return json.dumps({"error": f"Missing required parameter: '{required_param}'"}, ensure_ascii=False)

        # Check parameter types
        for param_name, param_value in params_dict.items():
            if param_name not in schema_properties:
                continue

            param_schema = schema_properties[param_name]
            expected_type = param_schema.get("type")

            # Handle anyOf types
            if "anyOf" in param_schema:
                valid_types = []
                allows_null = False
                for type_option in param_schema["anyOf"]:
                    if type_option.get("type") == "null":
                        allows_null = True
                    else:
                        valid_types.append(type_option.get("type"))

                if param_value is None:
                    if not allows_null:
                        return json.dumps({"error": f"Parameter '{param_name}' must not be null"}, ensure_ascii=False)
                else:
                    type_valid = False
                    for valid_type in valid_types:
                        if self._check_type(param_value, valid_type):
                            type_valid = True
                            break
                    if not type_valid:
                        return json.dumps({"error": f"Parameter '{param_name}' has the wrong type; expected type: {valid_types}, actual value: {type(param_value).__name__}"}, ensure_ascii=False)
            elif expected_type and not self._check_type(param_value, expected_type):
                return json.dumps({"error": f"Parameter '{param_name}' has the wrong type; expected type: {expected_type}, actual value: {type(param_value).__name__}"}, ensure_ascii=False)

        # Reject an empty origin; treat coordinates and place names differently
        if "origin" in params_dict:
            origin = params_dict["origin"]
            if not origin or not origin.strip():
                return json.dumps({"error": "Parameter 'origin' must not be empty"}, ensure_ascii=False)
            origin = origin.strip()
            if len(origin) >= 3 and origin[:3].isdigit():
                coord_error = self._validate_coordinate(origin, "origin")
                if coord_error:
                    return coord_error

        # Reject an empty destination; treat coordinates and place names differently
        if "destination" in params_dict:
            destination = params_dict["destination"]
            if not destination or not destination.strip():
                return json.dumps({"error": "Parameter 'destination' must not be empty"}, ensure_ascii=False)
            destination = destination.strip()
            if len(destination) >= 3 and destination[:3].isdigit():
                coord_error = self._validate_coordinate(destination, "destination")
                if coord_error:
                    return coord_error

        # Reject empty keywords
        if "keywords" in params_dict:
            if not params_dict["keywords"] or not params_dict["keywords"].strip():
                return json.dumps({"error": "Parameter 'keywords' must not be empty"}, ensure_ascii=False)

        # Validate the mode value
        if "mode" in params_dict:
            valid_modes = ["driving", "walking", "bicycling"]
            if params_dict["mode"] not in valid_modes:
                return json.dumps({"error": f"Parameter 'mode' has an invalid value; it should be one of {valid_modes}, actual value: '{params_dict['mode']}'"}, ensure_ascii=False)

        # Validate route_range
        if "route_range" in params_dict:
            route_range = params_dict["route_range"]
            if route_range < 1 or route_range > 3000:
                return json.dumps({"error": f"Parameter 'route_range' is out of range; it should be between 1 and 3000, actual value: {route_range}"}, ensure_ascii=False)

        # Validate route_index
        if "route_index" in params_dict:
            route_index = params_dict["route_index"]
            if route_index < 1:
                return json.dumps({"error": f"Parameter 'route_index' has a minimum value of 1, actual value: {route_index}"}, ensure_ascii=False)

        # Validate poi_limit
        if "poi_limit" in params_dict:
            poi_limit = params_dict["poi_limit"]
            if poi_limit < 1 or poi_limit > 50:
                return json.dumps({"error": f"Parameter 'poi_limit' is out of range; it should be between 1 and 50, actual value: {poi_limit}"}, ensure_ascii=False)

        # Validate the city name
        if "city" in params_dict and params_dict["city"] is not None:
            city = params_dict["city"]
            if city.strip() and not validate_city_name(city):
                return json.dumps({"error": f"Parameter 'city' is not a valid city/administrative division name: '{city}'"}, ensure_ascii=False)

        return ''

    def _validate_coordinate(self, location: str, param_name: str) -> str:
        """Validate a lon,lat coordinate; only a comma-separated pair is accepted."""
        parts = location.split(",")
        if len(parts) != 2:
            return json.dumps({"error": f"Parameter '{param_name}' has an invalid coordinate format; it should be 'longitude,latitude' (comma-separated), actual value: '{location}'"}, ensure_ascii=False)
        try:
            lon = float(parts[0].strip())
            lat = float(parts[1].strip())
        except ValueError:
            return json.dumps({"error": f"The longitude and latitude in parameter '{param_name}' must be valid numbers, actual value: '{location}'"}, ensure_ascii=False)
        if not (-180 <= lon <= 180):
            return json.dumps({"error": f"Parameter '{param_name}' longitude (lon) is out of range; it should be between -180 and 180, actual value: {lon}"}, ensure_ascii=False)
        if not (-90 <= lat <= 90):
            return json.dumps({"error": f"Parameter '{param_name}' latitude (lat) is out of range; it should be between -90 and 90, actual value: {lat}"}, ensure_ascii=False)
        return ''

    def _check_type(self, value, expected_type: str) -> bool:
        """Check whether a value matches the expected JSON-schema type."""
        type_mapping = {
            "string": str,
            "integer": int,
            "number": (int, float),
            "boolean": bool,
            "array": list,
            "object": dict,
            "null": type(None)
        }
        expected_python_type = type_mapping.get(expected_type)
        if expected_python_type is None:
            return True
        return isinstance(value, expected_python_type)


search_along_route = SearchAlongRoute()
