#!/usr/bin/env python3
"""
Create and POST a transaction bundle.

This script demonstrates how to create a transaction bundle containing
multiple resources (Patient, Encounter, Observations) with temporary
references (urn:uuid:) and POST it to a FHIR server.

Usage:
    python 04-transaction-bundle.py
    python 04-transaction-bundle.py --server http://localhost:8080/fhir
    python 04-transaction-bundle.py --show-request
"""

import json
import os
import uuid
from datetime import datetime
from typing import Dict, Optional

import click
import requests
from dotenv import load_dotenv
from fhir.resources.bundle import Bundle, BundleEntry, BundleEntryRequest
from fhir.resources.codeableconcept import CodeableConcept
from fhir.resources.coding import Coding
from fhir.resources.encounter import Encounter
from fhir.resources.humanname import HumanName
from fhir.resources.identifier import Identifier
from fhir.resources.observation import Observation, ObservationComponent
from fhir.resources.patient import Patient
from fhir.resources.period import Period
from fhir.resources.quantity import Quantity
from fhir.resources.reference import Reference
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.table import Table

# Load environment variables
load_dotenv()

console = Console()


def create_transaction_bundle() -> tuple[Bundle, Dict[str, str]]:
    """
    Create a transaction bundle with Patient, Encounter, and Observations.

    Returns:
        Tuple of (Bundle, dict of resource UUIDs)
    """
    # Generate UUIDs for temporary references
    patient_uuid = f"urn:uuid:{uuid.uuid4()}"
    encounter_uuid = f"urn:uuid:{uuid.uuid4()}"
    bp_obs_uuid = f"urn:uuid:{uuid.uuid4()}"
    weight_obs_uuid = f"urn:uuid:{uuid.uuid4()}"

    # Create Patient
    patient = Patient(
        identifier=[
            Identifier(
                system="http://hospital.example.com/mrn",
                value=f"MRN{uuid.uuid4().hex[:8].upper()}",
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

    # Create Encounter
    encounter = Encounter(
        status="finished",
        class_=Coding(
            system="http://terminology.hl7.org/CodeSystem/v3-ActCode",
            code="AMB",
        ),
        subject=Reference(reference=patient_uuid),
        period=Period(
            start=datetime.now().isoformat() + "Z",
            end=datetime.now().isoformat() + "Z",
        ),
    )

    # Create Blood Pressure Observation
    bp_obs = Observation(
        status="final",
        category=[
            CodeableConcept(
                coding=[
                    Coding(
                        system="http://terminology.hl7.org/CodeSystem/observation-category",
                        code="vital-signs",
                    )
                ]
            )
        ],
        code=CodeableConcept(
            coding=[
                Coding(
                    system="http://loinc.org",
                    code="85354-9",
                    display="Blood pressure panel",
                )
            ]
        ),
        subject=Reference(reference=patient_uuid),
        encounter=Reference(reference=encounter_uuid),
        effectiveDateTime=datetime.now().isoformat() + "Z",
        component=[
            ObservationComponent(
                code=CodeableConcept(
                    coding=[
                        Coding(
                            system="http://loinc.org",
                            code="8480-6",
                            display="Systolic blood pressure",
                        )
                    ]
                ),
                valueQuantity=Quantity(
                    value=140,
                    unit="mmHg",
                    system="http://unitsofmeasure.org",
                    code="mm[Hg]",
                ),
            ),
            ObservationComponent(
                code=CodeableConcept(
                    coding=[
                        Coding(
                            system="http://loinc.org",
                            code="8462-4",
                            display="Diastolic blood pressure",
                        )
                    ]
                ),
                valueQuantity=Quantity(
                    value=90,
                    unit="mmHg",
                    system="http://unitsofmeasure.org",
                    code="mm[Hg]",
                ),
            ),
        ],
    )

    # Create Weight Observation
    weight_obs = Observation(
        status="final",
        category=[
            CodeableConcept(
                coding=[
                    Coding(
                        system="http://terminology.hl7.org/CodeSystem/observation-category",
                        code="vital-signs",
                    )
                ]
            )
        ],
        code=CodeableConcept(
            coding=[
                Coding(
                    system="http://loinc.org",
                    code="29463-7",
                    display="Body weight",
                )
            ]
        ),
        subject=Reference(reference=patient_uuid),
        encounter=Reference(reference=encounter_uuid),
        effectiveDateTime=datetime.now().isoformat() + "Z",
        valueQuantity=Quantity(
            value=75.5,
            unit="kg",
            system="http://unitsofmeasure.org",
            code="kg",
        ),
    )

    # Create Bundle
    bundle = Bundle(
        type="transaction",
        entry=[
            BundleEntry(
                fullUrl=patient_uuid,
                resource=patient,
                request=BundleEntryRequest(
                    method="POST",
                    url="Patient",
                ),
            ),
            BundleEntry(
                fullUrl=encounter_uuid,
                resource=encounter,
                request=BundleEntryRequest(
                    method="POST",
                    url="Encounter",
                ),
            ),
            BundleEntry(
                fullUrl=bp_obs_uuid,
                resource=bp_obs,
                request=BundleEntryRequest(
                    method="POST",
                    url="Observation",
                ),
            ),
            BundleEntry(
                fullUrl=weight_obs_uuid,
                resource=weight_obs,
                request=BundleEntryRequest(
                    method="POST",
                    url="Observation",
                ),
            ),
        ],
    )

    uuids = {
        "patient": patient_uuid,
        "encounter": encounter_uuid,
        "bp_observation": bp_obs_uuid,
        "weight_observation": weight_obs_uuid,
    }

    return bundle, uuids


def post_bundle(server_url: str, bundle_data: Dict) -> Optional[Dict]:
    """
    POST a bundle to the FHIR server.

    Args:
        server_url: Base URL of FHIR server
        bundle_data: Bundle data as dictionary

    Returns:
        Response JSON if successful, None otherwise
    """
    headers = {"Content-Type": "application/fhir+json"}

    try:
        response = requests.post(
            server_url, json=bundle_data, headers=headers, timeout=10
        )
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


def display_bundle_request(bundle_data: Dict) -> None:
    """Display the bundle request in formatted output."""
    json_str = json.dumps(bundle_data, indent=2)
    syntax = Syntax(json_str, "json", theme="monokai", line_numbers=True)
    console.print(Panel(syntax, title="Transaction Bundle Request", expand=False))


def display_bundle_response(response: Dict) -> None:
    """Display the bundle response in formatted output."""
    table = Table(title="Transaction Response")
    table.add_column("Entry", style="cyan")
    table.add_column("Status", style="green")
    table.add_column("Location", style="magenta")
    table.add_column("ID", style="yellow")

    for i, entry in enumerate(response.get("entry", [])):
        status = entry.get("status", "Unknown")
        location = entry.get("location", "N/A")
        resource_id = "N/A"

        # Extract ID from location (e.g., "Patient/123/_history/1" -> "123")
        if location and "/" in location:
            parts = location.split("/")
            if len(parts) >= 2:
                resource_id = parts[1]

        table.add_row(str(i + 1), status, location, resource_id)

    console.print(table)

    # Show full response
    json_str = json.dumps(response, indent=2)
    syntax = Syntax(json_str, "json", theme="monokai", line_numbers=False)
    console.print(Panel(syntax, title="Full Response", expand=False))


def extract_created_ids(response: Dict) -> Dict[str, str]:
    """
    Extract created resource IDs from transaction response.

    Args:
        response: Transaction response bundle

    Returns:
        Dictionary mapping resource types to their IDs
    """
    created_ids = {}

    for i, entry in enumerate(response.get("entry", [])):
        location = entry.get("location", "")
        if location and "/" in location:
            parts = location.split("/")
            if len(parts) >= 2:
                resource_type = parts[0]
                resource_id = parts[1]
                created_ids[resource_type] = resource_id

    return created_ids


@click.command()
@click.option(
    "--server",
    default=None,
    help="FHIR server URL (default: from FHIR_SERVER env var)",
)
@click.option(
    "--show-request",
    is_flag=True,
    help="Show the bundle request before posting",
)
@click.option(
    "--show-response",
    is_flag=True,
    default=True,
    help="Show the bundle response",
)
def main(
    server: Optional[str],
    show_request: bool,
    show_response: bool,
) -> None:
    """Create and POST a transaction bundle."""

    # Get server URL
    if not server:
        server = os.getenv("FHIR_SERVER", "http://localhost:8080/fhir")

    console.print(
        Panel(
            f"[bold cyan]Transaction Bundle Creator[/bold cyan]\n"
            f"Server: {server}",
            title="Configuration",
        )
    )

    # Create bundle
    console.print("\n[bold]Creating transaction bundle...[/bold]")
    bundle, uuids = create_transaction_bundle()
    bundle_data = bundle.dict(by_alias=True, exclude_none=True)

    # Show request if requested
    if show_request:
        display_bundle_request(bundle_data)

    # Show summary
    console.print(f"\n[bold]Bundle Summary:[/bold]")
    console.print(f"  Type: [cyan]{bundle_data['type']}[/cyan]")
    console.print(f"  Entries: [cyan]{len(bundle_data['entry'])}[/cyan]")
    for i, entry in enumerate(bundle_data["entry"]):
        resource_type = entry["resource"]["resourceType"]
        method = entry["request"]["method"]
        console.print(f"    {i + 1}. {method} {resource_type}")

    # POST bundle
    console.print("\n[bold]Posting bundle to server...[/bold]")
    response = post_bundle(server, bundle_data)

    if response:
        console.print("[green]✅ Bundle posted successfully![/green]")

        if show_response:
            display_bundle_response(response)

        # Extract and display created IDs
        created_ids = extract_created_ids(response)
        if created_ids:
            console.print("\n[bold cyan]Created Resources:[/bold cyan]")
            for resource_type, resource_id in created_ids.items():
                console.print(f"  {resource_type}: [green]{resource_id}[/green]")
    else:
        console.print("[red]Failed to post bundle[/red]")

    console.print("\n[bold green]✅ Done![/bold green]")


if __name__ == "__main__":
    main()
