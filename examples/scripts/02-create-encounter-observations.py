#!/usr/bin/env python3
"""
Create Encounter with linked Observations.

This script demonstrates how to create an Encounter resource with multiple
linked Observations (blood pressure with components, weight, and glucose).
Uses LOINC codes and UCUM units for proper terminology.

Usage:
    python 02-create-encounter-observations.py --patient-id patient-001
    python 02-create-encounter-observations.py --patient-id patient-001 --server http://localhost:8080/fhir
"""

import json
import os
from datetime import datetime
from typing import Dict, List, Optional

import click
import requests
from dotenv import load_dotenv
from fhir.resources.codeableconcept import CodeableConcept
from fhir.resources.coding import Coding
from fhir.resources.encounter import Encounter
from fhir.resources.observation import Observation, ObservationComponent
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


def create_encounter(patient_id: str, practitioner_id: str = "doc-001") -> Encounter:
    """
    Create an Encounter resource.

    Args:
        patient_id: Reference to Patient resource
        practitioner_id: Reference to Practitioner resource

    Returns:
        Encounter resource
    """
    encounter = Encounter(
        status="finished",
        class_=Coding(
            system="http://terminology.hl7.org/CodeSystem/v3-ActCode",
            code="AMB",
            display="Ambulatory",
        ),
        type=[
            CodeableConcept(
                coding=[
                    Coding(
                        system="http://snomed.info/sct",
                        code="185347001",
                        display="Encounter for problem",
                    )
                ]
            )
        ],
        subject=Reference(reference=f"Patient/{patient_id}"),
        participant=[
            {
                "type": [
                    CodeableConcept(
                        coding=[
                            Coding(
                                system="http://terminology.hl7.org/CodeSystem/v3-ParticipationType",
                                code="PPRF",
                                display="Primary Performer",
                            )
                        ]
                    )
                ],
                "individual": Reference(reference=f"Practitioner/{practitioner_id}"),
            }
        ],
        period=Period(
            start=datetime.now().isoformat() + "Z",
            end=datetime.now().isoformat() + "Z",
        ),
        serviceProvider=Reference(reference="Organization/org-001"),
    )
    return encounter


def create_blood_pressure_observation(
    patient_id: str, encounter_id: str
) -> Observation:
    """
    Create Blood Pressure Observation with systolic and diastolic components.

    Args:
        patient_id: Reference to Patient resource
        encounter_id: Reference to Encounter resource

    Returns:
        Observation resource with components
    """
    observation = Observation(
        status="final",
        category=[
            CodeableConcept(
                coding=[
                    Coding(
                        system="http://terminology.hl7.org/CodeSystem/observation-category",
                        code="vital-signs",
                        display="Vital Signs",
                    )
                ]
            )
        ],
        code=CodeableConcept(
            coding=[
                Coding(
                    system="http://loinc.org",
                    code="85354-9",
                    display="Blood pressure panel with all children optional",
                )
            ]
        ),
        subject=Reference(reference=f"Patient/{patient_id}"),
        encounter=Reference(reference=f"Encounter/{encounter_id}"),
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
    return observation


def create_weight_observation(patient_id: str, encounter_id: str) -> Observation:
    """
    Create Weight Observation.

    Args:
        patient_id: Reference to Patient resource
        encounter_id: Reference to Encounter resource

    Returns:
        Observation resource
    """
    observation = Observation(
        status="final",
        category=[
            CodeableConcept(
                coding=[
                    Coding(
                        system="http://terminology.hl7.org/CodeSystem/observation-category",
                        code="vital-signs",
                        display="Vital Signs",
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
        subject=Reference(reference=f"Patient/{patient_id}"),
        encounter=Reference(reference=f"Encounter/{encounter_id}"),
        effectiveDateTime=datetime.now().isoformat() + "Z",
        valueQuantity=Quantity(
            value=75.5,
            unit="kg",
            system="http://unitsofmeasure.org",
            code="kg",
        ),
    )
    return observation


def create_glucose_observation(patient_id: str, encounter_id: str) -> Observation:
    """
    Create Glucose Observation.

    Args:
        patient_id: Reference to Patient resource
        encounter_id: Reference to Encounter resource

    Returns:
        Observation resource
    """
    observation = Observation(
        status="final",
        category=[
            CodeableConcept(
                coding=[
                    Coding(
                        system="http://terminology.hl7.org/CodeSystem/observation-category",
                        code="laboratory",
                        display="Laboratory",
                    )
                ]
            )
        ],
        code=CodeableConcept(
            coding=[
                Coding(
                    system="http://loinc.org",
                    code="2345-7",
                    display="Glucose [Mass/volume] in Serum or Plasma",
                )
            ]
        ),
        subject=Reference(reference=f"Patient/{patient_id}"),
        encounter=Reference(reference=f"Encounter/{encounter_id}"),
        effectiveDateTime=datetime.now().isoformat() + "Z",
        valueQuantity=Quantity(
            value=95,
            unit="mg/dL",
            system="http://unitsofmeasure.org",
            code="mg/dL",
        ),
        referenceRange=[
            {
                "low": Quantity(value=70, unit="mg/dL"),
                "high": Quantity(value=100, unit="mg/dL"),
            }
        ],
        interpretation=[
            CodeableConcept(
                coding=[
                    Coding(
                        system="http://terminology.hl7.org/CodeSystem/v3-ObservationInterpretation",
                        code="N",
                        display="Normal",
                    )
                ]
            )
        ],
    )
    return observation


def post_resource(
    server_url: str, resource_type: str, resource_data: Dict
) -> Optional[Dict]:
    """
    POST a resource to the FHIR server.

    Args:
        server_url: Base URL of FHIR server
        resource_type: Type of resource
        resource_data: Resource data as dictionary

    Returns:
        Response JSON if successful, None otherwise
    """
    url = f"{server_url}/{resource_type}"
    headers = {"Content-Type": "application/fhir+json"}

    try:
        response = requests.post(url, json=resource_data, headers=headers, timeout=10)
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


def display_resource(resource_type: str, resource_json: Dict) -> None:
    """Display resource in formatted output."""
    console.print(f"[green]✅ {resource_type}[/green]", end=" ")
    if "id" in resource_json:
        console.print(f"ID: [cyan]{resource_json['id']}[/cyan]")
    else:
        console.print()


@click.command()
@click.option(
    "--patient-id",
    required=True,
    help="Patient ID to link observations to",
)
@click.option(
    "--encounter-id",
    default="encounter-001",
    help="Encounter ID (default: encounter-001)",
)
@click.option(
    "--server",
    default=None,
    help="FHIR server URL (default: from FHIR_SERVER env var)",
)
@click.option(
    "--show-json",
    is_flag=True,
    help="Show JSON for each resource",
)
def main(
    patient_id: str,
    encounter_id: str,
    server: Optional[str],
    show_json: bool,
) -> None:
    """Create Encounter with linked Observations."""

    # Get server URL
    if not server:
        server = os.getenv("FHIR_SERVER", "http://localhost:8080/fhir")

    console.print(
        Panel(
            f"[bold cyan]Encounter & Observations Creator[/bold cyan]\n"
            f"Server: {server}\n"
            f"Patient ID: {patient_id}",
            title="Configuration",
        )
    )

    # Create Encounter
    console.print("\n[bold]Creating Encounter...[/bold]")
    encounter = create_encounter(patient_id)
    encounter_json = encounter.dict(by_alias=True, exclude_none=True)
    encounter_result = post_resource(server, "Encounter", encounter_json)

    if encounter_result:
        display_resource("Encounter", encounter_result)
        encounter_id = encounter_result.get("id", encounter_id)
        if show_json:
            syntax = Syntax(
                json.dumps(encounter_result, indent=2), "json", theme="monokai"
            )
            console.print(Panel(syntax, title="Encounter JSON", expand=False))
    else:
        console.print("[red]Failed to create Encounter[/red]")
        return

    # Create Blood Pressure Observation
    console.print("\n[bold]Creating Blood Pressure Observation...[/bold]")
    bp_obs = create_blood_pressure_observation(patient_id, encounter_id)
    bp_json = bp_obs.dict(by_alias=True, exclude_none=True)
    bp_result = post_resource(server, "Observation", bp_json)
    if bp_result:
        display_resource("Blood Pressure", bp_result)
        if show_json:
            syntax = Syntax(json.dumps(bp_result, indent=2), "json", theme="monokai")
            console.print(Panel(syntax, title="BP Observation JSON", expand=False))
    else:
        console.print("[red]Failed to create Blood Pressure Observation[/red]")

    # Create Weight Observation
    console.print("\n[bold]Creating Weight Observation...[/bold]")
    weight_obs = create_weight_observation(patient_id, encounter_id)
    weight_json = weight_obs.dict(by_alias=True, exclude_none=True)
    weight_result = post_resource(server, "Observation", weight_json)
    if weight_result:
        display_resource("Weight", weight_result)
        if show_json:
            syntax = Syntax(
                json.dumps(weight_result, indent=2), "json", theme="monokai"
            )
            console.print(Panel(syntax, title="Weight Observation JSON", expand=False))
    else:
        console.print("[red]Failed to create Weight Observation[/red]")

    # Create Glucose Observation
    console.print("\n[bold]Creating Glucose Observation...[/bold]")
    glucose_obs = create_glucose_observation(patient_id, encounter_id)
    glucose_json = glucose_obs.dict(by_alias=True, exclude_none=True)
    glucose_result = post_resource(server, "Observation", glucose_json)
    if glucose_result:
        display_resource("Glucose", glucose_result)
        if show_json:
            syntax = Syntax(
                json.dumps(glucose_result, indent=2), "json", theme="monokai"
            )
            console.print(Panel(syntax, title="Glucose Observation JSON", expand=False))
    else:
        console.print("[red]Failed to create Glucose Observation[/red]")

    console.print("\n[bold green]✅ Done![/bold green]")


if __name__ == "__main__":
    main()
