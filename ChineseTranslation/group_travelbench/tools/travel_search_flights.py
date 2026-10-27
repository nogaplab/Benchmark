"""
Flight search tool for GroupTravelbench.
"""
import json
import re
from datetime import datetime
from typing import Optional
from ..core.tools import SandboxBaseTool
from .get_adcode import validate_city_name

DATE_PATTERN = re.compile(r'^\d{4}-\d{2}-\d{2}$')
TIME_PATTERN = re.compile(r'^\d{2}:\d{2}$')

class TravelSearchFlights(SandboxBaseTool):
    """Flight search tool with sandbox caching support."""

    def __init__(self, cache_dir: Optional[str] = None):
        input_schema = {
            "type": "object",
            "properties": {
                "origin": {
                    "description": "Departure city, e.g. \"Beijing\".",
                    "type": "string"
                },
                "destination": {
                    "description": "Arrival city, e.g. \"Shanghai\".",
                    "type": "string"
                },
                "date": {
                    "description": "Date, YYYY-MM-DD. One day per query.",
                    "type": "string"
                },
                "depart_time_start": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Earliest takeoff time, HH:MM."
                },
                "depart_time_end": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Latest takeoff time, HH:MM."
                },
                "sort_by": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Sort order: depart_time (default)/price/duration."
                },
                "airport": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Airport keyword filter, e.g. \"Hongqiao\", \"Daxing\"."
                }
            },
            "required": [
                "origin",
                "destination",
                "date"
            ]
        }

        super().__init__(
            name="travel_search_flights",
            description='Domestic flight search. Using the time/sort/airport parameters to narrow the range is recommended.',
            input_schema=input_schema,
            cache_dir=cache_dir
        )

    def _validate_parameters(self, params: str) -> str:
        """Validate parameters."""
        try:
            params_dict = json.loads(params)
        except json.JSONDecodeError as e:
            return json.dumps({"error": f"Invalid JSON format: {str(e)}"}, ensure_ascii=False)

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

        # origin is required and must be a valid city name
        if "origin" in params_dict:
            origin = params_dict["origin"]
            if not origin or not origin.strip():
                return json.dumps({"error": "Parameter 'origin' must not be empty"}, ensure_ascii=False)
            if not validate_city_name(origin):
                return json.dumps({"error": f"Parameter 'origin' is not a valid city/administrative division name: '{origin}'"}, ensure_ascii=False)

        # destination is required and must be a valid city name
        if "destination" in params_dict:
            destination = params_dict["destination"]
            if not destination or not destination.strip():
                return json.dumps({"error": "Parameter 'destination' must not be empty"}, ensure_ascii=False)
            if not validate_city_name(destination):
                return json.dumps({"error": f"Parameter 'destination' is not a valid city/administrative division name: '{destination}'"}, ensure_ascii=False)

        # Validate the date format
        if "date" in params_dict:
            date_str = params_dict["date"]
            if not DATE_PATTERN.match(date_str):
                return json.dumps({"error": f'Invalid date format: "{date_str}"; it should be "YYYY-MM-DD"'}, ensure_ascii=False)
            try:
                datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                return json.dumps({"error": f'Parameter date is not a valid date: "{date_str}"'}, ensure_ascii=False)

        # Validate depart_time_start
        if "depart_time_start" in params_dict and params_dict["depart_time_start"] is not None:
            time_error = self._validate_time_format(params_dict["depart_time_start"], "depart_time_start")
            if time_error:
                return time_error

        # Validate depart_time_end
        if "depart_time_end" in params_dict and params_dict["depart_time_end"] is not None:
            time_error = self._validate_time_format(params_dict["depart_time_end"], "depart_time_end")
            if time_error:
                return time_error

        # Require depart_time_start <= depart_time_end
        if (params_dict.get("depart_time_start") is not None and
                params_dict.get("depart_time_end") is not None):
            if params_dict["depart_time_start"] > params_dict["depart_time_end"]:
                return json.dumps({"error": "Parameter 'depart_time_start' must not be later than 'depart_time_end'"}, ensure_ascii=False)

        # Validate sort_by
        if "sort_by" in params_dict and params_dict["sort_by"] is not None:
            valid_sort_values = ["depart_time", "price", "duration"]
            if params_dict["sort_by"] not in valid_sort_values:
                return json.dumps({"error": f"Parameter 'sort_by' has an invalid value; it should be one of {valid_sort_values}, actual value: '{params_dict['sort_by']}'"}, ensure_ascii=False)

        return ''

    def _validate_time_format(self, time_str: str, param_name: str) -> str:
        """Validate an HH:MM time string."""
        if not TIME_PATTERN.match(time_str):
            return json.dumps({"error": f"Parameter '{param_name}' has an invalid format; it should be 'HH:MM', actual value: '{time_str}'"}, ensure_ascii=False)
        try:
            hour, minute = time_str.split(":")
            hour, minute = int(hour), int(minute)
            if not (0 <= hour <= 23):
                return json.dumps({"error": f"Parameter '{param_name}' hour is out of range; it should be between 00 and 23, actual value: '{time_str}'"}, ensure_ascii=False)
            if not (0 <= minute <= 59):
                return json.dumps({"error": f"Parameter '{param_name}' minute is out of range; it should be between 00 and 59, actual value: '{time_str}'"}, ensure_ascii=False)
        except ValueError:
            return json.dumps({"error": f"Parameter '{param_name}' is not a valid time: '{time_str}'"}, ensure_ascii=False)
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


travel_search_flights = TravelSearchFlights()
