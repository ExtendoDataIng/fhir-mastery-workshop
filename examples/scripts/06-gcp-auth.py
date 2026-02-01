#!/usr/bin/env python3
"""
Google Cloud Healthcare API authentication and FHIR operations.

This script demonstrates how to authenticate with Google Cloud Healthcare API
and perform FHIR operations. Falls back to local HAPI FHIR if GCP is not available.

Usage:
    python 06-gcp-auth.py --gcp  # Use GCP Healthcare API
    python 06-gcp-auth.py --local  # Use local HAPI FHIR
    python 06-gcp-auth.py --list-patients  # List patients
"""

import json
import os
from typing import Dict, Optional

import click
import requests
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.syntax import Syntax
from rich.table import Table

# Load environment variables
load_dotenv()

console = Console()


class FHIRClient:
    """FHIR Client with support for GCP Healthcare API and local HAPI FHIR."""

    def __init__(self, use_gcp: bool = False, server_url: Optional[str] = None):
        """
        Initialize FHIR Client.

        Args:
            use_gcp: Use Google Cloud Healthcare API
            server_url: Custom server URL (overrides defaults)
        """
        self.use_gcp = use_gcp
        self.token = None
        self.token_expiry = None

        if server_url:
            self.server_url = server_url
        elif use_gcp:
            # GCP Healthcare API URL format
            project = os.getenv("GCP_PROJECT_ID", "your-project")
            location = os.getenv("GCP_LOCATION", "us-central1")
            dataset = os.getenv("GCP_DATASET", "your-dataset")
            fhir_store = os.getenv("GCP_FHIR_STORE", "your-fhir-store")

            self.server_url = (
                f"https://healthcare.googleapis.com/v1/projects/{project}/"
                f"locations/{location}/datasets/{dataset}/"
                f"fhirStores/{fhir_store}/fhir"
            )
        else:
            # Local HAPI FHIR
            self.server_url = os.getenv(
                "FHIR_SERVER", "http://localhost:8080/fhir"
            )

    def authenticate_gcp(self) -> bool:
        """
        Authenticate with Google Cloud using Application Default Credentials.

        Returns:
            True if authentication successful, False otherwise
        """
        try:
            from google.auth import default
            from google.auth.transport.requests import Request

            credentials, project = default()

            # Refresh token if needed
            if credentials.expired:
                credentials.refresh(Request())

            self.token = credentials.token
            return True

        except ImportError:
            console.print(
                "[yellow]⚠️  google-cloud-auth not installed. "
                "Install with: pip install google-cloud-auth[/yellow]"
            )
            return False
        except Exception as e:
            console.print(f"[red]❌ GCP Authentication Error: {str(e)}[/red]")
            return False

    def get_headers(self) -> Dict[str, str]:
        """
        Get HTTP headers for requests.

        Returns:
            Dictionary of headers
        """
        headers = {"Content-Type": "application/fhir+json"}

        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"

        return headers

    def get(self, resource_type: str, resource_id: Optional[str] = None) -> Optional[Dict]:
        """
        GET a resource from FHIR server.

        Args:
            resource_type: Type of resource (Patient, Observation, etc.)
            resource_id: Optional resource ID

        Returns:
            Resource data if successful, None otherwise
        """
        if resource_id:
            url = f"{self.server_url}/{resource_type}/{resource_id}"
        else:
            url = f"{self.server_url}/{resource_type}"

        try:
            response = requests.get(url, headers=self.get_headers(), timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            console.print(f"[red]❌ Request Error: {str(e)}[/red]")
            return None

    def post(self, resource_type: str, resource_data: Dict) -> Optional[Dict]:
        """
        POST a resource to FHIR server.

        Args:
            resource_type: Type of resource
            resource_data: Resource data as dictionary

        Returns:
            Response data if successful, None otherwise
        """
        url = f"{self.server_url}/{resource_type}"

        try:
            response = requests.post(
                url, json=resource_data, headers=self.get_headers(), timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            console.print(f"[red]❌ Request Error: {str(e)}[/red]")
            return None

    def search(
        self, resource_type: str, params: Optional[Dict] = None
    ) -> Optional[Dict]:
        """
        Search for resources on FHIR server.

        Args:
            resource_type: Type of resource
            params: Search parameters

        Returns:
            Bundle response if successful, None otherwise
        """
        url = f"{self.server_url}/{resource_type}"

        try:
            response = requests.get(
                url, params=params, headers=self.get_headers(), timeout=10
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            console.print(f"[red]❌ Request Error: {str(e)}[/red]")
            return None


def display_resource(resource: Dict) -> None:
    """Display resource in formatted output."""
    json_str = json.dumps(resource, indent=2)
    syntax = Syntax(json_str, "json", theme="monokai", line_numbers=False)
    console.print(Panel(syntax, title="Resource", expand=False))


def display_bundle_table(bundle: Dict) -> None:
    """Display bundle entries in a table."""
    table = Table(title="Search Results")
    table.add_column("ID", style="cyan")
    table.add_column("Type", style="green")
    table.add_column("Name/Code", style="magenta")

    for entry in bundle.get("entry", []):
        resource = entry.get("resource", {})
        resource_type = resource.get("resourceType", "Unknown")
        resource_id = resource.get("id", "N/A")

        # Get display name based on resource type
        display_name = "N/A"
        if resource_type == "Patient":
            if resource.get("name"):
                name_obj = resource["name"][0]
                given = " ".join(name_obj.get("given", []))
                family = name_obj.get("family", "")
                display_name = f"{family}, {given}".strip()
        elif resource_type == "Observation":
            if resource.get("code", {}).get("coding"):
                display_name = resource["code"]["coding"][0].get("display", "N/A")

        table.add_row(resource_id, resource_type, display_name)

    console.print(table)


@click.command()
@click.option(
    "--gcp",
    is_flag=True,
    help="Use Google Cloud Healthcare API",
)
@click.option(
    "--local",
    is_flag=True,
    help="Use local HAPI FHIR",
)
@click.option(
    "--list-patients",
    is_flag=True,
    help="List all patients",
)
@click.option(
    "--get-patient",
    default=None,
    help="Get specific patient by ID",
)
@click.option(
    "--list-observations",
    is_flag=True,
    help="List all observations",
)
@click.option(
    "--server",
    default=None,
    help="Custom FHIR server URL",
)
def main(
    gcp: bool,
    local: bool,
    list_patients: bool,
    get_patient: Optional[str],
    list_observations: bool,
    server: Optional[str],
) -> None:
    """Google Cloud Healthcare API FHIR operations."""

    # Determine which server to use
    use_gcp = gcp and not local
    if use_gcp:
        console.print("[bold cyan]Using Google Cloud Healthcare API[/bold cyan]")
    else:
        console.print("[bold cyan]Using Local HAPI FHIR[/bold cyan]")

    # Create client
    client = FHIRClient(use_gcp=use_gcp, server_url=server)

    console.print(
        Panel(
            f"[bold cyan]FHIR Client[/bold cyan]\n"
            f"Server: {client.server_url}",
            title="Configuration",
        )
    )

    # Authenticate if using GCP
    if use_gcp:
        console.print("\n[bold]Authenticating with GCP...[/bold]")
        if client.authenticate_gcp():
            console.print("[green]✅ GCP Authentication successful[/green]")
        else:
            console.print("[yellow]⚠️  GCP Authentication failed, continuing anyway[/yellow]")

    # List patients
    if list_patients:
        console.print("\n[bold]Listing Patients...[/bold]")
        bundle = client.search("Patient", {"_count": 10})
        if bundle:
            total = bundle.get("total", 0)
            console.print(f"[bold]Total Patients: {total}[/bold]")
            display_bundle_table(bundle)
        else:
            console.print("[red]Failed to list patients[/red]")

    # Get specific patient
    elif get_patient:
        console.print(f"\n[bold]Getting Patient {get_patient}...[/bold]")
        patient = client.get("Patient", get_patient)
        if patient:
            console.print("[green]✅ Patient retrieved[/green]")
            display_resource(patient)
        else:
            console.print("[red]Failed to get patient[/red]")

    # List observations
    elif list_observations:
        console.print("\n[bold]Listing Observations...[/bold]")
        bundle = client.search("Observation", {"_count": 10})
        if bundle:
            total = bundle.get("total", 0)
            console.print(f"[bold]Total Observations: {total}[/bold]")
            display_bundle_table(bundle)
        else:
            console.print("[red]Failed to list observations[/red]")

    else:
        console.print(
            "[yellow]Please provide an operation flag "
            "(--list-patients, --get-patient, --list-observations)[/yellow]"
        )

    console.print("\n[bold green]✅ Done![/bold green]")


if __name__ == "__main__":
    main()
