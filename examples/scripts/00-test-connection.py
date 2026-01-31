#!/usr/bin/env python3
"""
Test de conexión a servidores FHIR
Verifica conectividad con HAPI local y GCP Healthcare API
"""

import os
import sys
import requests
from rich.console import Console
from rich.table import Table
from rich import print as rprint
from dotenv import load_dotenv

load_dotenv()

console = Console()


def test_hapi_local():
    """Test HAPI FHIR local"""
    url = os.getenv("HAPI_LOCAL_URL", "http://localhost:8080/fhir")
    
    try:
        response = requests.get(f"{url}/metadata", timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get("resourceType") == "CapabilityStatement":
                version = data.get("fhirVersion", "Unknown")
                server_name = data.get("software", {}).get("name", "Unknown")
                
                return {
                    "status": "✅ OK",
                    "url": url,
                    "version": version,
                    "server": server_name,
                    "error": None
                }
        
        return {
            "status": "❌ FAIL",
            "url": url,
            "version": None,
            "server": None,
            "error": f"HTTP {response.status_code}"
        }
    
    except requests.exceptions.ConnectionError:
        return {
            "status": "❌ FAIL",
            "url": url,
            "version": None,
            "server": None,
            "error": "Connection refused. HAPI no está corriendo?"
        }
    except Exception as e:
        return {
            "status": "❌ FAIL",
            "url": url,
            "version": None,
            "server": None,
            "error": str(e)
        }


def test_gcp_healthcare():
    """Test GCP Healthcare API"""
    project = os.getenv("GCP_PROJECT_ID")
    location = os.getenv("GCP_LOCATION", "us-central1")
    dataset = os.getenv("GCP_DATASET_ID")
    fhir_store = os.getenv("GCP_FHIR_STORE_ID")
    
    if not all([project, dataset, fhir_store]):
        return {
            "status": "⏭️  SKIP",
            "url": "Not configured",
            "version": None,
            "server": None,
            "error": "GCP not configured in .env"
        }
    
    try:
        from google.auth import default
        from google.auth.transport.requests import Request
        
        credentials, _ = default()
        credentials.refresh(Request())
        
        url = f"https://healthcare.googleapis.com/v1/projects/{project}/locations/{location}/datasets/{dataset}/fhirStores/{fhir_store}/fhir"
        
        headers = {
            "Authorization": f"Bearer {credentials.token}",
            "Content-Type": "application/fhir+json"
        }
        
        response = requests.get(f"{url}/metadata", headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            
            if data.get("resourceType") == "CapabilityStatement":
                version = data.get("fhirVersion", "Unknown")
                
                return {
                    "status": "✅ OK",
                    "url": f"{project}/{dataset}/{fhir_store}",
                    "version": version,
                    "server": "GCP Healthcare API",
                    "error": None
                }
        
        return {
            "status": "❌ FAIL",
            "url": f"{project}/{dataset}/{fhir_store}",
            "version": None,
            "server": None,
            "error": f"HTTP {response.status_code}: {response.text[:100]}"
        }
    
    except ImportError:
        return {
            "status": "❌ FAIL",
            "url": "GCP",
            "version": None,
            "server": None,
            "error": "google-cloud-healthcare not installed"
        }
    except Exception as e:
        return {
            "status": "❌ FAIL",
            "url": "GCP",
            "version": None,
            "server": None,
            "error": str(e)
        }


def test_python_libraries():
    """Test Python FHIR libraries"""
    results = []
    
    try:
        import fhir.resources
        results.append(("fhir.resources", "✅", fhir.resources.__version__))
    except ImportError as e:
        results.append(("fhir.resources", "❌", str(e)))
    
    try:
        import fhirclient
        results.append(("fhirclient", "✅", fhirclient.__version__))
    except ImportError as e:
        results.append(("fhirclient", "❌", str(e)))
    
    try:
        import requests
        results.append(("requests", "✅", requests.__version__))
    except ImportError as e:
        results.append(("requests", "❌", str(e)))
    
    return results


def main():
    console.print("\n[bold cyan]🔍 FHIR Connectivity Test[/bold cyan]\n")
    
    table = Table(title="FHIR Servers")
    table.add_column("Server", style="cyan")
    table.add_column("Status", style="magenta")
    table.add_column("URL / Endpoint", style="green")
    table.add_column("FHIR Version", style="yellow")
    table.add_column("Notes", style="white")
    
    hapi_result = test_hapi_local()
    table.add_row(
        "HAPI Local",
        hapi_result["status"],
        hapi_result["url"],
        hapi_result["version"] or "-",
        hapi_result["error"] or hapi_result.get("server", "-")
    )
    
    gcp_result = test_gcp_healthcare()
    table.add_row(
        "GCP Healthcare",
        gcp_result["status"],
        gcp_result["url"],
        gcp_result["version"] or "-",
        gcp_result["error"] or gcp_result.get("server", "-")
    )
    
    console.print(table)
    
    console.print("\n[bold cyan]📦 Python Libraries[/bold cyan]\n")
    
    lib_table = Table()
    lib_table.add_column("Library", style="cyan")
    lib_table.add_column("Status", style="magenta")
    lib_table.add_column("Version / Error", style="white")
    
    lib_results = test_python_libraries()
    for lib, status, version in lib_results:
        lib_table.add_row(lib, status, version)
    
    console.print(lib_table)
    
    console.print("\n[bold cyan]📋 Summary[/bold cyan]\n")
    
    all_ok = True
    
    if "✅" not in hapi_result["status"]:
        console.print("[red]❌ HAPI FHIR local no está disponible[/red]")
        console.print(f"   Error: {hapi_result['error']}")
        console.print("   [yellow]Solución: docker-compose -f infrastructure/docker/hapi-fhir/docker-compose.yml up -d[/yellow]\n")
        all_ok = False
    else:
        console.print("[green]✅ HAPI FHIR local: OK[/green]")
    
    if "✅" in gcp_result["status"]:
        console.print("[green]✅ GCP Healthcare API: OK[/green]")
    elif "⏭️" in gcp_result["status"]:
        console.print("[yellow]⏭️  GCP Healthcare API: No configurado (opcional)[/yellow]")
    else:
        console.print("[red]❌ GCP Healthcare API: Error[/red]")
        console.print(f"   Error: {gcp_result['error']}")
        console.print("   [yellow]Ver: docs/setup/gcp-healthcare-api.md[/yellow]\n")
    
    for lib, status, _ in lib_results:
        if "❌" in status:
            console.print(f"[red]❌ {lib}: No instalado[/red]")
            console.print(f"   [yellow]Solución: pip install {lib}[/yellow]\n")
            all_ok = False
    
    if all_ok:
        console.print("\n[bold green]🎉 Todo listo para comenzar el curso![/bold green]\n")
        return 0
    else:
        console.print("\n[bold red]⚠️  Hay errores que corregir antes de continuar[/bold red]\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
