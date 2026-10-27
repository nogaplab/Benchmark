"""
POI search tool for GroupTravelbench.
"""
import json
from typing import Optional
from ..core.tools import SandboxBaseTool
from .get_adcode import validate_city_name


class SearchPoi(SandboxBaseTool):
    """POI search tool with sandbox caching support."""

    def __init__(self, cache_dir: Optional[str] = None):
        input_schema = {
            "type": "object",
            "properties": {
                "keywords": {
                    "description": "Search keywords, e.g. \"Hotel\", \"Hot Pot\", \"Scenic Spot\". Pass only category/name words.",
                    "type": "string"
                },
                "city": {
                    "description": "City name, e.g. \"Beijing\", \"Shanghai\".",
                    "type": "string"
                },
                "region": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "District/county-level administrative division name, e.g. \"Chaoyang District\", \"Pudong New Area\". Only standard administrative divisions are supported; do not include road names/Business District names."
                },
                "location": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Center point for a nearby search: coordinates or a place name."
                },
                "radius_km": {
                    "anyOf": [
                        {"type": "number"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Search radius (km); default 5."
                },
                "price_min": {
                    "anyOf": [
                        {"type": "number"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Minimum price (yuan). Combining it with region to narrow the range is recommended for better filtering."
                },
                "price_max": {
                    "anyOf": [
                        {"type": "number"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Maximum price (yuan). Combining it with region to narrow the range is recommended for better filtering."
                },
                "sort_by": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Sort order: relevance/distance/rating/price_low/price_high."
                },
                "page": {
                    "default": 1,
                    "description": "Page number.",
                    "type": "integer"
                },
                "page_size": {
                    "default": 10,
                    "description": "Number of results per page; maximum 20.",
                    "type": "integer"
                }
            },
            "required": [
                "keywords",
                "city"
            ]
        }

        super().__init__(
            name="search_poi",
            description='Search POIs (Scenic Spot/Hotel/Restaurant, etc.). Use when looking for places to eat, stay or visit.',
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

        # Reject empty keywords
        if "keywords" in params_dict:
            if not params_dict["keywords"] or not params_dict["keywords"].strip():
                return json.dumps({"error": "Parameter 'keywords' must not be empty"}, ensure_ascii=False)

        # city is required and must be a valid city name
        if "city" in params_dict:
            if not params_dict["city"] or not params_dict["city"].strip():
                return json.dumps({"error": "Parameter 'city' must not be empty"}, ensure_ascii=False)
            if not validate_city_name(params_dict["city"]):
                return json.dumps({"error": f"Parameter 'city' is not a valid city/administrative division name: '{params_dict['city']}'"}, ensure_ascii=False)

        # Validate sort_by
        if "sort_by" in params_dict and params_dict["sort_by"] is not None:
            valid_sort_values = ["relevance", "distance", "rating", "price_low", "price_high"]
            if params_dict["sort_by"] not in valid_sort_values:
                return json.dumps({"error": f"Parameter 'sort_by' has an invalid value; it should be one of {valid_sort_values}, actual value: '{params_dict['sort_by']}'"}, ensure_ascii=False)

        # Validate page_size
        if "page_size" in params_dict:
            page_size = params_dict["page_size"]
            if page_size < 1 or page_size > 20:
                return json.dumps({"error": f"Parameter 'page_size' is out of range; it should be between 1 and 20, actual value: {page_size}"}, ensure_ascii=False)

        # Validate page
        if "page" in params_dict:
            page = params_dict["page"]
            if page < 1:
                return json.dumps({"error": f"Parameter 'page' has a minimum value of 1, actual value: {page}"}, ensure_ascii=False)

        # Validate radius_km
        if "radius_km" in params_dict and params_dict["radius_km"] is not None:
            radius_km = params_dict["radius_km"]
            if radius_km <= 0:
                return json.dumps({"error": f"Parameter 'radius_km' must be greater than 0, actual value: {radius_km}"}, ensure_ascii=False)

        # Validate price_min / price_max
        if "price_min" in params_dict and params_dict["price_min"] is not None:
            if params_dict["price_min"] < 0:
                return json.dumps({"error": f"Parameter 'price_min' must not be negative, actual value: {params_dict['price_min']}"}, ensure_ascii=False)

        if "price_max" in params_dict and params_dict["price_max"] is not None:
            if params_dict["price_max"] < 0:
                return json.dumps({"error": f"Parameter 'price_max' must not be negative, actual value: {params_dict['price_max']}"}, ensure_ascii=False)

        if ("price_min" in params_dict and params_dict.get("price_min") is not None and
                "price_max" in params_dict and params_dict.get("price_max") is not None):
            if params_dict["price_min"] > params_dict["price_max"]:
                return json.dumps({"error": f"Parameter 'price_min' must not be greater than 'price_max'"}, ensure_ascii=False)

        # Validate location when it looks like a coordinate
        if "location" in params_dict and params_dict["location"] is not None:
            location = params_dict["location"].strip()
            if not location:
                return json.dumps({"error": "Parameter 'location' must not be empty"}, ensure_ascii=False)
            # Treat the value as a coordinate when the first three characters are digits
            if len(location) >= 3 and location[:3].isdigit():
                location_error = self._validate_location_coordinate(location)
                if location_error:
                    return location_error

        return ''

    def _validate_location_coordinate(self, location: str) -> str:
        """Validate a ``location`` coordinate (lon,lat); only a comma-separated pair is accepted."""
        parts = location.split(",")

        if len(parts) != 2:
            return json.dumps({"error": f"location has an invalid coordinate format; it should be 'longitude,latitude' (comma-separated), actual value: '{location}'"}, ensure_ascii=False)

        try:
            lon = float(parts[0].strip())
            lat = float(parts[1].strip())
        except ValueError:
            return json.dumps({"error": f"The longitude and latitude in location must be valid numbers, actual value: '{location}'"}, ensure_ascii=False)

        if not (-180 <= lon <= 180):
            return json.dumps({"error": f"location longitude (lon) is out of range; it should be between -180 and 180, actual value: {lon}"}, ensure_ascii=False)

        if not (-90 <= lat <= 90):
            return json.dumps({"error": f"location latitude (lat) is out of range; it should be between -90 and 90, actual value: {lat}"}, ensure_ascii=False)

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


search_poi = SearchPoi()
