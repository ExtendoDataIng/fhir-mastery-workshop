#!/usr/bin/env python3
"""
Demonstrate FHIR search operations.

This script shows how to perform various search operations on a FHIR server:
- Simple searches (by name, date)
- Searches with _include
- Pagination
- Sorting

Usage:
    python 03-search-operations.py --search-name García
    python 03-search-operations.py --search-date 1980-05-15
    python 03-search-operations.py --search-name García --include
"""

import os
from typing import Dict, List, Optional

import click
import requests
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# Load environment variables
load_dotenv()

console = Console()


def search_patients(
    server_url: str,
    name: Optional[str] = None,
    birthdate: Optional[str] = None,
    gender: Optional[str] = None,
    include_practitioners: bool = False,
    page_size: int = 10,
    sort_by: Optional[str] = None,
) -> Optional[Dict]:
    """
    Search for patients on FHIR server.

    Args:
        server_url: Base URL of FHIR server
        name: Patient name to search for
        birthdate: Patient birthdate to search for
        gender: Patient gender (male, female, other, unknown)
        include_practitioners: Include referenced practitioners
        page_size: Number of results per page
        sort_by: Field to sort by (name, birthdate, etc.)

    Returns:
        Bundle response if successful, None otherwise
    """
    url = f"{server_url}/Patient"
    params = {"_count": page_size}

    if name:
        params["name"] = name
    if birthdate:
        params["birthdate"] = birthdate
    if gender:
        params["gender"] = gender
    if include_practitioners:
        params["_include"] = "Patient:general-practitioner"
    if sort_by:
        params["_sort"] = sort_by

    try:
        response = requests.get(url, params=params, timeout=10)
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


def search_observations(
    server_url: str,
    code: Optional[str] = None,
    patient_id: Optional[str] = None,
    page_size: int = 10,
) -> Optional[Dict]:
    """
    Search for observations on FHIR server.

    Args:
        server_url: Base URL of FHIR server
        code: LOINC code to search for
        patient_id: Patient ID to filter by
        page_size: Number of results per page

    Returns:
        Bundle response if successful, None otherwise
    """
    url = f"{server_url}/Observation"
    params = {"_count": page_size}

    if code:
        params["code"] = code
    if patient_id:
        params["subject"] = f"Patient/{patient_id}"

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        console.print(
            f"[red]❌ Connection Error:[/red] Could not connect to {server_url}"
        )
        return None
    except requests.exceptions.HTTPError as e:
        console.print(f"[red]❌ HTTP Error:[/red] {e.response.status_code}")
        return None
    except requests.exceptions.RequestException as e:
        console.print(f"[red]❌ Request Error:[/red] {str(e)}")
        return None


def display_patient_table(bundle: Dict) -> None:
    """Display patients in a formatted table."""
    table = Table(title="Search Results - Patients")
    table.add_column("ID", style="cyan")
    table.add_column("Name", style="green")
    table.add_column("Gender", style="magenta")
    table.add_column("Birth Date", style="yellow")

    for entry in bundle.get("entry", []):
        resource = entry.get("resource", {})
        if resource.get("resourceType") == "Patient":
            patient_id = resource.get("id", "N/A")
            name = "N/A"
            if resource.get("name"):
                name_obj = resource["name"][0]
                given = " ".join(name_obj.get("given", []))
                family = name_obj.get("family", "")
                name = f"{family}, {given}".strip()

            gender = resource.get("gender", "N/A")
            birthdate = resource.get("birthDate", "N/A")

            table.add_row(patient_id, name, gender, birthdate)

    console.print(table)


def display_observation_table(bundle: Dict) -> None:
    """Display observations in a formatted table."""
    table = Table(title="Search Results - Observations")
    table.add_column("ID", style="cyan")
    table.add_column("Code", style="green")
    table.add_column("Value", style="magenta")
    table.add_column("Status", style="yellow")

    for entry in bundle.get("entry", []):
        resource = entry.get("resource", {})
        if resource.get("resourceType") == "Observation":
            obs_id = resource.get("id", "N/A")
            code = "N/A"
            if resource.get("code", {}).get("coding"):
                code = resource["code"]["coding"][0].get("display", "N/A")

            value = "N/A"
            if resource.get("valueQuantity"):
                qty = resource["valueQuantity"]
                value = f"{qty.get('value')} {qty.get('unit', '')}"
            elif resource.get("valueCodeableConcept"):
                value = resource["valueCodeableConcept"].get("text", "N/A")

            status = resource.get("status", "N/A")

            table.add_row(obs_id, code, value, status)

    console.print(table)


def paginate_results(server_url: str, bundle: Dict, page_size: int = 10) -> None:
    """
    Paginate through search results.

    Args:
        server_url: Base URL of FHIR server
        bundle: Initial bundle response
        page_size: Number of results per page
    """
    total = bundle.get("total", 0)
    console.print(f"\n[bold]Total Results: {total}[/bold]")

    page = 1
    while True:
        # Display current page
        resource_type = bundle.get("entry", [{}])[0].get("resource", {}).get(
            "resourceType"
        )
        if resource_type == "Patient":
            display_patient_table(bundle)
        elif resource_type == "Observation":
            display_observation_table(bundle)

        # Check for next page
        next_link = None
        for link in bundle.get("link", []):
            if link.get("relation") == "next":
                next_link = link.get("url")
                break

        if not next_link:
            console.print("\n[yellow]No more pages[/yellow]")
            break

        # Ask user if they want to continue
        console.print(f"\n[bold]Page {page}[/bold]")
        if click.confirm("Load next page?"):
            try:
                response = requests.get(next_link, timeout=10)
                response.raise_for_status()
                bundle = response.json()
                page += 1
            except requests.exceptions.RequestException as e:
                console.print(f"[red]Error loading next page: {str(e)}[/red]")
                break
        else:
            break


@click.command()
@click.option(
    "--search-name",
    default=None,
    help="Search patients by name",
)
@click.option(
    "--search-date",
    default=None,
    help="Search patients by birthdate",
)
@click.option(
    "--search-gender",
    default=None,
    help="Search patients by gender (male, female, other, unknown)",
)
@click.option(
    "--search-observation",
    default=None,
    help="Search observations by LOINC code",
)
@click.option(
    "--patient-id",
    default=None,
    help="Filter observations by patient ID",
)
@click.option(
    "--include",
    is_flag=True,
    help="Include referenced practitioners",
)
@click.option(
    "--sort",
    default=None,
    help="Sort results by field (name, birthdate, etc.)",
)
@click.option(
    "--server",
    default=None,
    help="FHIR server URL (default: from FHIR_SERVER env var)",
)
@click.option(
    "--page-size",
    default=10,
    help="Number of results per page",
)
@click.option(
    "--paginate",
    is_flag=True,
    help="Enable pagination through results",
)
def main(
    search_name: Optional[str],
    search_date: Optional[str],
    search_gender: Optional[str],
    search_observation: Optional[str],
    patient_id: Optional[str],
    include: bool,
    sort: Optional[str],
    server: Optional[str],
    page_size: int,
    paginate: bool,
) -> None:
    """Demonstrate FHIR search operations."""

    # Get server URL
    if not server:
        server = os.getenv("FHIR_SERVER", "http://localhost:8080/fhir")

    console.print(
        Panel(
            f"[bold cyan]FHIR Search Operations[/bold cyan]\n"
            f"Server: {server}",
            title="Configuration",
        )
    )

    # Search patients
    if search_name or search_date or search_gender:
        console.print("\n[bold]Searching Patients...[/bold]")
        bundle = search_patients(
            server,
            name=search_name,
            birthdate=search_date,
            gender=search_gender,
            include_practitioners=include,
            page_size=page_size,
            sort_by=sort,
        )

        if bundle:
            if paginate:
                paginate_results(server, bundle, page_size)
            else:
                display_patient_table(bundle)
                total = bundle.get("total", 0)
                console.print(f"\n[bold]Total Results: {total}[/bold]")
        else:
            console.print("[red]Search failed[/red]")

    # Search observations
    elif search_observation or patient_id:
        console.print("\n[bold]Searching Observations...[/bold]")
        bundle = search_observations(
            server,
            code=search_observation,
            patient_id=patient_id,
            page_size=page_size,
        )

        if bundle:
            if paginate:
                paginate_results(server, bundle, page_size)
            else:
                display_observation_table(bundle)
                total = bundle.get("total", 0)
                console.print(f"\n[bold]Total Results: {total}[/bold]")
        else:
            console.print("[red]Search failed[/red]")

    else:
        console.print(
            "[yellow]Please provide search criteria (--search-name, --search-date, "
            "--search-gender, --search-observation, or --patient-id)[/yellow]"
        )

    console.print("\n[bold green]✅ Done![/bold green]")


if __name__ == "__main__":
    main()
