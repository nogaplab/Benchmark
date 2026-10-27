"""
Weather query tool for GroupTravelbench.
"""
import json
import re
from datetime import datetime
from typing import Optional
from ..core.tools import SandboxBaseTool
from .get_adcode import validate_city_name

DATE_PATTERN = re.compile(r'^\d{4}-\d{2}-\d{2}$')


class MapsWeather(SandboxBaseTool):
    """Weather query tool with sandbox caching support."""

    def __init__(self, cache_dir: Optional[str] = None):
        input_schema = {
            "type": "object",
            "properties": {
                "location": {
                    "description": "City name",
                    "type": "string"
                },
                "date": {
                    "description": "Date, in YYYY-MM-DD format",
                    "type": "string"
                },
                "days": {
                    "default": 0,
                    "description": "Number of additional days to query. Returns the weather from date to date+days, days+1 days in total; only weather forecasts within the next 5 days are supported, and accurate forecast data cannot be provided for dates beyond that range.",
                    "type": "integer"
                }
            },
            "required": [
                "location",
                "date"
            ]
        }

        super().__init__(
            name="maps_weather",
            description='Weather query: look up by city name and date; weather forecasts within the next 5 days are supported. Accurate forecasts cannot be provided for the part beyond the 5-day range. Example date format: 2023-03-01',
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

            if expected_type and not self._check_type(param_value, expected_type):
                return json.dumps({"error": f"Parameter '{param_name}' has the wrong type; expected type: {expected_type}, actual value: {type(param_value).__name__}"}, ensure_ascii=False)

        # Reject an empty location
        if "location" in params_dict:
            location = params_dict["location"]
            if not location or not location.strip():
                return json.dumps({"error": "Parameter 'location' must not be empty"}, ensure_ascii=False)
            # The location must be a valid administrative name
            if not validate_city_name(location):
                return json.dumps({"error": f"The city/administrative division '{location}' given in parameter 'location' does not exist or cannot be recognized"}, ensure_ascii=False)

        # Validate the date format
        if "date" in params_dict:
            date_str = params_dict["date"]
            if not DATE_PATTERN.match(date_str):
                return json.dumps({"error": f"Invalid date format: \"{date_str}\"; it should be \"YYYY-MM-DD\""}, ensure_ascii=False)
            try:
                datetime.strptime(date_str, "%Y-%m-%d")
            except ValueError:
                return json.dumps({"error": f"Parameter date is not a valid date: \"{date_str}\""}, ensure_ascii=False)

        # Validate the days range
        if "days" in params_dict:
            days = params_dict["days"]
            if days < 0:
                return json.dumps({"error": "Parameter 'days' has a minimum value of 0"}, ensure_ascii=False)
            if days > 4:
                return json.dumps({"error": f"Parameter 'days' is out of range; only weather forecasts within the next 5 days are supported (the maximum value of days is 4, days+1 days in total), actual value: {days}"}, ensure_ascii=False)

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


maps_weather = MapsWeather()
