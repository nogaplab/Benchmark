"""
Train search tool for GroupTravelbench.
"""
import json
import re
from datetime import datetime
from typing import Optional
from ..core.tools import SandboxBaseTool
from .get_adcode import validate_city_name

DATE_PATTERN = re.compile(r'^\d{4}-\d{2}-\d{2}$')
TIME_PATTERN = re.compile(r'^\d{2}:\d{2}$')

class TravelSearchTrains(SandboxBaseTool):
    """Train search tool with sandbox caching support."""

    def __init__(self, cache_dir: Optional[str] = None):
        input_schema = {
            "type": "object",
            "properties": {
                "origin": {
                    "description": "Departure city name, e.g. \"Guangzhou\", \"Beijing\".",
                    "type": "string"
                },
                "destination": {
                    "description": "Arrival city name, e.g. \"Shanghai\", \"Chongqing\".",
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
                    "description": "Earliest departure time, HH:MM."
                },
                "depart_time_end": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Latest departure time, HH:MM."
                },
                "sort_by": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Sort order: depart_time (default, earliest to latest)/depart_time_desc (latest to earliest)/duration/price. G/D/C trains take priority."
                },
                "train_type_filter": {
                    "anyOf": [
                        {"type": "string"},
                        {"type": "null"}
                    ],
                    "default": None,
                    "description": "Train type filter: high_speed/high_speed_and_emu/regular."
                }
            },
            "required": [
                "origin",
                "destination",
                "date"
            ]
        }

        super().__init__(
            name="travel_search_trains",
            description='Domestic Train/High-Speed Rail search. Using the train type/time/sort parameters to narrow the range is recommended.',
            input_schema=input_schema,
            cache_dir=cache_dir
        )

    def _validate_parameters(self, params: str) -> str:
        """Validate parameters."""
        try:
            args = json.loads(params)
        except json.JSONDecodeError as e:
            return json.dumps({"error": f"Invalid JSON format: {str(e)}"}, ensure_ascii=False)

        if not isinstance(args, dict):
            return json.dumps({"error": "Parameters must be a JSON object"}, ensure_ascii=False)

        schema_properties = self.input_schema.get("properties", {})
        required_params = set(self.input_schema.get("required", []))

        # Reject unknown parameters
        unknown_params = set(args.keys()) - set(schema_properties.keys())
        if unknown_params:
            unknown_list = ', '.join(f"'{p}'" for p in sorted(unknown_params))
            valid_list = ', '.join(f"'{p}'" for p in sorted(schema_properties.keys()))
            return json.dumps({"error": f"Contains unknown parameters: {unknown_list}. Valid parameters are: {valid_list}"}, ensure_ascii=False)

        # Check that all required parameters are present
        missing_params = required_params - set(args.keys())
        if missing_params:
            missing_list = ', '.join(f"'{p}'" for p in sorted(missing_params))
            return json.dumps({"error": f"Missing required parameters: {missing_list}"}, ensure_ascii=False)

        # Check parameter types
        for param_name, param_value in args.items():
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
        if "origin" in args:
            origin = args["origin"]
            if not origin or not origin.strip():
                return json.dumps({"error": "Parameter 'origin' must not be empty"}, ensure_ascii=False)
            if not validate_city_name(origin):
                return json.dumps({"error": f"Parameter 'origin' is not a valid city/administrative division name: '{origin}'"}, ensure_ascii=False)

        # destination is required and must be a valid city name
        if "destination" in args:
            destination = args["destination"]
            if not destination or not destination.strip():
                return json.dumps({"error": "Parameter 'destination' must not be empty"}, ensure_ascii=False)
            if not validate_city_name(destination):
                return json.dumps({"error": f"Parameter 'destination' is not a valid city/administrative division name: '{destination}'"}, ensure_ascii=False)

        # Validate the date format
        if "date" in args:
            date_str = args["date"]
            if not DATE_PATTERN.match(date_str):
                return json.dumps({"error": f'Invalid date format: "{date_str}"; it should be "YYYY-MM-DD"'}, ensure_ascii=False)

            try:
                datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                return json.dumps({"error": f'Parameter date is not a valid date: "{date_str}"'}, ensure_ascii=False)

        # Validate depart_time_start
        if "depart_time_start" in args and args["depart_time_start"] is not None:
            time_error = self._validate_time_format(args["depart_time_start"], "depart_time_start")
            if time_error:
                return time_error

        # Validate depart_time_end
        if "depart_time_end" in args and args["depart_time_end"] is not None:
            time_error = self._validate_time_format(args["depart_time_end"], "depart_time_end")
            if time_error:
                return time_error

        # Require depart_time_start <= depart_time_end
        if (args.get("depart_time_start") is not None and
                args.get("depart_time_end") is not None):
            if args["depart_time_start"] > args["depart_time_end"]:
                return json.dumps({"error": "Parameter 'depart_time_start' must not be later than 'depart_time_end'"}, ensure_ascii=False)

        # Validate sort_by
        if "sort_by" in args and args["sort_by"] is not None:
            valid_sort_values = ["depart_time", "depart_time_desc", "duration", "price"]
            if args["sort_by"] not in valid_sort_values:
                return json.dumps({"error": f"Parameter 'sort_by' has an invalid value; it should be one of {valid_sort_values}, actual value: '{args['sort_by']}'"}, ensure_ascii=False)

        # Validate train_type_filter
        if "train_type_filter" in args and args["train_type_filter"] is not None:
            valid_filter_values = ["high_speed", "high_speed_and_emu", "regular"]
            if args["train_type_filter"] not in valid_filter_values:
                return json.dumps({"error": f"Parameter 'train_type_filter' has an invalid value; it should be one of {valid_filter_values}, actual value: '{args['train_type_filter']}'"}, ensure_ascii=False)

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


travel_search_trains = TravelSearchTrains()
