#!/usr/bin/env python3
"""
Validate FHIR resources using the $validate operation.

This script demonstrates how to validate FHIR resources against the
FHIR specification and parse OperationOutcome responses.

Usage:
    python 05-validate-resources.py --valid
    python 05-validate-resources.py --invalid
    python 05-validate-resources.py --custom-json patient.json
"""

import json
import os
from typing import Dict, Optional, Tuple

import click
import requests
from dotenv import load_dotenv
from fhir.resources.humanname import HumanName
from fhir.resources.identifier import Identifier
from fhir.resources.patient import Patient
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.table import Table

# Load environment variables
load_dotenv()

console = Console()


def create_valid_patient() -> Patient:
    """Create a valid Patient resource."""
    patient = Patient(
        identifier=[
            Identifier(
                system="http://hospital.example.com/mrn",
                value="MRN123456",
            )
        ],
        name=[
            HumanName(
                use="official",
                family="García",
                given=["Juan"],
            )
        ],
        gender="male",
        birthDate="1980-05-15",
    )
    return patient


def create_invalid_patient() -> Dict:
    """Create an invalid Patient resource (missing required fields)."""
    # Missing required 'name' field
    patient = {
        "resourceType": "Patient",
        "identifier": [
            {
                "system": "http://hospital.example.com/mrn",
                "value": "MRN123456",
            }
        ],
        "gender": "invalid-gender",  # Invalid value
        "birthDate": "not-a-date",  # Invalid date format
    }
    return patient


def validate_resource(
    server_url: str, resource_type: str, resource_data: Dict
) -> Optional[Dict]:
    """
    Validate a resource using the $validate operation.

    Args:
        server_url: Base URL of FHIR server
        resource_type: Type of resource (Patient, Observation, etc.)
        resource_data: Resource data as dictionary

    Returns:
        OperationOutcome response if successful, None otherwise
    """
    url = f"{server_url}/{resource_type}/$validate"
    headers = {"Content-Type": "application/fhir+json"}

    try:
        response = requests.post(url, json=resource_data, headers=headers, timeout=10)
        # Note: $validate returns 200 even if validation fails
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        console.print(
            f"[red]❌ Connection Error:[/red] Could not connect to {server_url}"
        )
        return None
    except requests.exceptions.HTTPError as e:
        console.print(f"[red]❌ HTTP Error:[/red] {e.response.status_code}")
        console.print(f"[red]{e.response.text}[/red]")
        return None
    except requests.exceptions.RequestException as e:
        console.print(f"[red]❌ Request Error:[/red] {str(e)}")
        return None


def parse_operation_outcome(outcome: Dict) -> Tuple[bool, list]:
    """
    Parse OperationOutcome response.

    Args:
        outcome: OperationOutcome resource

    Returns:
        Tuple of (is_valid, list of issues)
    """
    issues = []

    for issue in outcome.get("issue", []):
        severity = issue.get("severity", "unknown")
        code = issue.get("code", "unknown")
        message = issue.get("details", {}).get("text", "No message")
        expression = issue.get("expression", [])

        issues.append(
            {
                "severity": severity,
                "code": code,
                "message": message,
                "expression": expression,
            }
        )

    # Resource is valid if there are no errors or fatal issues
    is_valid = not any(
        issue["severity"] in ["error", "fatal"] for issue in issues
    )

    return is_valid, issues


def display_validation_result(
    resource_type: str, is_valid: bool, issues: list
) -> None:
    """Display validation result in formatted output."""
    if is_valid:
        console.print(f"\n[bold green]✅ {resource_type} is VALID[/bold green]")
    else:
        console.print(f"\n[bold red]❌ {resource_type} is INVALID[/bold red]")

    if issues:
        table = Table(title="Validation Issues")
        table.add_column("Severity", style="cyan")
        table.add_column("Code", style="magenta")
        table.add_column("Message", style="yellow")
        table.add_column("Expression", style="green")

        for issue in issues:
            severity = issue["severity"]
            code = issue["code"]
            message = issue["message"]
            expression = ", ".join(issue["expression"]) if issue["expression"] else "N/A"

            # Color code severity
            if severity == "error":
                severity_display = f"[red]{severity}[/red]"
            elif severity == "warning":
                severity_display = f"[yellow]{severity}[/yellow]"
            elif severity == "information":
                severity_display = f"[blue]{severity}[/blue]"
            else:
                severity_display = severity

            table.add_row(severity_display, code, message, expression)

        console.print(table)
    else:
        console.print("[green]No issues found[/green]")


def display_operation_outcome(outcome: Dict) -> None:
    """Display full OperationOutcome in formatted output."""
    json_str = json.dumps(outcome, indent=2)
    syntax = Syntax(json_str, "json", theme="monokai", line_numbers=False)
    console.print(Panel(syntax, title="OperationOutcome", expand=False))


def load_resource_from_file(file_path: str) -> Optional[Dict]:
    """
    Load a resource from a JSON file.

    Args:
        file_path: Path to JSON file

    Returns:
        Resource data if successful, None otherwise
    """
    try:
        with open(file_path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        console.print(f"[red]❌ File not found: {file_path}[/red]")
        return None
    except json.JSONDecodeError:
        console.print(f"[red]❌ Invalid JSON in file: {file_path}[/red]")
        return None


@click.command()
@click.option(
    "--valid",
    is_flag=True,
    help="Validate a valid Patient resource",
)
@click.option(
    "--invalid",
    is_flag=True,
    help="Validate an invalid Patient resource",
)
@click.option(
    "--custom-json",
    default=None,
    help="Validate a custom resource from JSON file",
)
@click.option(
    "--server",
    default=None,
    help="FHIR server URL (default: from FHIR_SERVER env var)",
)
@click.option(
    "--show-outcome",
    is_flag=True,
    help="Show full OperationOutcome response",
)
def main(
    valid: bool,
    invalid: bool,
    custom_json: Optional[str],
    server: Optional[str],
    show_outcome: bool,
) -> None:
    """Validate FHIR resources using $validate operation."""

    # Get server URL
    if not server:
        server = os.getenv("FHIR_SERVER", "http://localhost:8080/fhir")

    console.print(
        Panel(
            f"[bold cyan]FHIR Resource Validator[/bold cyan]\n"
            f"Server: {server}",
            title="Configuration",
        )
    )

    # Determine which resource to validate
    if valid:
        console.print("\n[bold]Validating valid Patient resource...[/bold]")
        patient = create_valid_patient()
        resource_data = patient.dict(by_alias=True, exclude_none=True)
        resource_type = "Patient"

    elif invalid:
        console.print("\n[bold]Validating invalid Patient resource...[/bold]")
        resource_data = create_invalid_patient()
        resource_type = "Patient"

    elif custom_json:
        console.print(f"\n[bold]Validating resource from {custom_json}...[/bold]")
        resource_data = load_resource_from_file(custom_json)
        if not resource_data:
            return
        resource_type = resource_data.get("resourceType", "Unknown")

    else:
        console.print(
            "[yellow]Please provide --valid, --invalid, or --custom-json[/yellow]"
        )
        return

    # Show resource being validated
    console.print(f"\n[bold]Resource Type:[/bold] {resource_type}")
    json_str = json.dumps(resource_data, indent=2)
    syntax = Syntax(json_str, "json", theme="monokai", line_numbers=False)
    console.print(Panel(syntax, title="Resource to Validate", expand=False))

    # Validate resource
    console.print("\n[bold]Validating...[/bold]")
    outcome = validate_resource(server, resource_type, resource_data)

    if outcome:
        # Parse outcome
        is_valid, issues = parse_operation_outcome(outcome)

        # Display result
        display_validation_result(resource_type, is_valid, issues)

        # Show full outcome if requested
        if show_outcome:
            display_operation_outcome(outcome)

    else:
        console.print("[red]Validation failed[/red]")

    console.print("\n[bold green]✅ Done![/bold green]")


if __name__ == "__main__":
    main()
