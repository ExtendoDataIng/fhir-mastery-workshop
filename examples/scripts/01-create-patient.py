#!/usr/bin/env python3
"""
Create Patient, Practitioner, and Organization resources.

This script demonstrates how to create basic FHIR resources using the
fhir.resources library and POST them to a FHIR server.

Usage:
    python 01-create-patient.py --server http://localhost:8080/fhir
    python 01-create-patient.py  # Uses FHIR_SERVER from .env
"""

import json
import os
import sys
from typing import Dict, Optional

import click
import requests
from dotenv import load_dotenv
from fhir.resources.address import Address
from fhir.resources.codeableconcept import CodeableConcept
from fhir.resources.coding import Coding
from fhir.resources.contactpoint import ContactPoint
from fhir.resources.humanname import HumanName
from fhir.resources.identifier import Identifier
from fhir.resources.organization import Organization
from fhir.resources.patient import Patient
from fhir.resources.practitioner import Practitioner
from fhir.resources.practitionerqualification import PractitionerQualification
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.table import Table

# Load environment variables
load_dotenv()

console = Console()


def create_patient() -> Patient:
    """Create a sample Patient resource."""
    patient = Patient(
        identifier=[
            Identifier(
                system="http://hospital.example.com/mrn",
                value="MRN123456",
                type=CodeableConcept(
                    coding=[
                        Coding(
                            system="http://terminology.hl7.org/CodeSystem/v2-0203",
                            code="MR",
                            display="Medical Record Number",
                        )
                    ]
                ),
            )
        ],
        name=[
            HumanName(
                use="official",
                family="García",
                given=["Juan", "Carlos"],
            )
        ],
        gender="male",
        birthDate="1980-05-15",
        telecom=[
            ContactPoint(
                system="phone",
                value="+34-91-123-4567",
                use="home",
            ),
            ContactPoint(
                system="email",
                value="juan.garcia@example.com",
            ),
        ],
        address=[
            Address(
                use="home",
                type="both",
                text="Calle Principal 123, Madrid, 28001, España",
                line=["Calle Principal 123"],
                city="Madrid",
                postalCode="28001",
                country="ES",
            )
        ],
    )
    return patient


def create_practitioner() -> Practitioner:
    """Create a sample Practitioner resource."""
    practitioner = Practitioner(
        identifier=[
            Identifier(
                system="http://hospital.example.com/npi",
                value="1234567890",
            )
        ],
        name=[
            HumanName(
                use="official",
                family="López",
                given=["María"],
                prefix=["Dr."],
            )
        ],
        gender="female",
        birthDate="1975-03-20",
        telecom=[
            ContactPoint(
                system="phone",
                value="+34-91-555-1234",
                use="work",
            ),
            ContactPoint(
                system="email",
                value="maria.lopez@hospital.example.com",
            ),
        ],
        address=[
            Address(
                use="work",
                line=["Calle Hospital 456"],
                city="Madrid",
                postalCode="28002",
                country="ES",
            )
        ],
        qualification=[
            PractitionerQualification(
                code=CodeableConcept(
                    coding=[
                        Coding(
                            system="http://terminology.hl7.org/CodeSystem/v2-0360",
                            code="MD",
                            display="Doctor of Medicine",
                        )
                    ]
                )
            )
        ],
    )
    return practitioner


def create_organization() -> Organization:
    """Create a sample Organization resource."""
    organization = Organization(
        identifier=[
            Identifier(
                system="http://hospital.example.com/facility-id",
                value="FAC001",
            )
        ],
        active=True,
        type=[
            CodeableConcept(
                coding=[
                    Coding(
                        system="http://terminology.hl7.org/CodeSystem/organization-type",
                        code="prov",
                        display="Healthcare Provider",
                    )
                ]
            )
        ],
        name="Hospital Central de Madrid",
        alias=["HCM", "Central Hospital"],
        telecom=[
            ContactPoint(
                system="phone",
                value="+34-91-123-4567",
                use="work",
            ),
            ContactPoint(
                system="email",
                value="info@hospital.example.com",
            ),
        ],
        address=[
            Address(
                use="work",
                type="both",
                text="Avenida Complutense 40, Madrid, 28040, España",
                line=["Avenida Complutense 40"],
                city="Madrid",
                postalCode="28040",
                country="ES",
            )
        ],
    )
    return organization


def post_resource(
    server_url: str, resource_type: str, resource_data: Dict
) -> Optional[Dict]:
    """
    POST a resource to the FHIR server.

    Args:
        server_url: Base URL of FHIR server
        resource_type: Type of resource (Patient, Practitioner, etc.)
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
    console.print(f"\n[bold cyan]✅ {resource_type} Created Successfully[/bold cyan]")

    # Show ID
    if "id" in resource_json:
        console.print(f"[green]ID:[/green] {resource_json['id']}")

    # Show JSON
    json_str = json.dumps(resource_json, indent=2)
    syntax = Syntax(json_str, "json", theme="monokai", line_numbers=False)
    console.print(Panel(syntax, title="Resource JSON", expand=False))


@click.command()
@click.option(
    "--server",
    default=None,
    help="FHIR server URL (default: from FHIR_SERVER env var)",
)
@click.option(
    "--patient-only",
    is_flag=True,
    help="Create only Patient resource",
)
@click.option(
    "--practitioner-only",
    is_flag=True,
    help="Create only Practitioner resource",
)
@click.option(
    "--organization-only",
    is_flag=True,
    help="Create only Organization resource",
)
def main(
    server: Optional[str],
    patient_only: bool,
    practitioner_only: bool,
    organization_only: bool,
) -> None:
    """Create Patient, Practitioner, and Organization resources."""

    # Get server URL
    if not server:
        server = os.getenv("FHIR_SERVER", "http://localhost:8080/fhir")

    console.print(
        Panel(
            f"[bold cyan]FHIR Resource Creator[/bold cyan]\n"
            f"Server: {server}",
            title="Configuration",
        )
    )

    # Determine which resources to create
    create_all = not (patient_only or practitioner_only or organization_only)

    # Create Patient
    if patient_only or create_all:
        console.print("\n[bold]Creating Patient...[/bold]")
        patient = create_patient()
        patient_json = patient.dict(by_alias=True, exclude_none=True)
        result = post_resource(server, "Patient", patient_json)
        if result:
            display_resource("Patient", result)
        else:
            console.print("[red]Failed to create Patient[/red]")

    # Create Practitioner
    if practitioner_only or create_all:
        console.print("\n[bold]Creating Practitioner...[/bold]")
        practitioner = create_practitioner()
        practitioner_json = practitioner.dict(by_alias=True, exclude_none=True)
        result = post_resource(server, "Practitioner", practitioner_json)
        if result:
            display_resource("Practitioner", result)
        else:
            console.print("[red]Failed to create Practitioner[/red]")

    # Create Organization
    if organization_only or create_all:
        console.print("\n[bold]Creating Organization...[/bold]")
        organization = create_organization()
        organization_json = organization.dict(by_alias=True, exclude_none=True)
        result = post_resource(server, "Organization", organization_json)
        if result:
            display_resource("Organization", result)
        else:
            console.print("[red]Failed to create Organization[/red]")

    console.print("\n[bold green]✅ Done![/bold green]")


if __name__ == "__main__":
    main()
