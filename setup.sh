#!/bin/bash

# ========================================
# FHIR Mastery Workshop - Setup Script
# ========================================

set -e  # Exit on error

echo "🚀 FHIR Mastery Workshop - Setup"
echo "=================================="
echo ""

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# ========================================
# 1. Verificar requisitos
# ========================================
echo -e "${BLUE}[1/8] Verificando requisitos...${NC}"

# Python
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 no encontrado. Instala Python 3.10+${NC}"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d ' ' -f 2 | cut -d '.' -f 1,2)
if (( $(echo "$PYTHON_VERSION < 3.10" | bc -l) )); then
    echo -e "${RED}❌ Python 3.10+ requerido. Versión actual: $PYTHON_VERSION${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Python $(python3 --version)${NC}"

# Docker
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker no encontrado. Instala Docker Desktop o Docker Engine${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Docker $(docker --version)${NC}"

# Docker Compose
if ! command -v docker-compose &> /dev/null && ! docker compose version &> /dev/null; then
    echo -e "${RED}❌ Docker Compose no encontrado${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Docker Compose disponible${NC}"

# Git
if ! command -v git &> /dev/null; then
    echo -e "${RED}❌ Git no encontrado${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Git $(git --version)${NC}"

echo ""

# ========================================
# 2. Crear branch de training
# ========================================
echo -e "${BLUE}[2/8] Configurando sesión de training...${NC}"

CURRENT_BRANCH=$(git branch --show-current)
if [[ $CURRENT_BRANCH == training-session/* ]]; then
    echo -e "${YELLOW}⚠️  Ya estás en una rama de training: ${CURRENT_BRANCH}${NC}"
    read -p "¿Quieres continuar con esta rama? (s/n): " CONTINUE
    if [[ $CONTINUE != "s" && $CONTINUE != "S" ]]; then
        exit 0
    fi
else
    read -p "Nombre de la sesión de training (ej: 2026-01-juan): " SESSION_NAME
    if [[ -z "$SESSION_NAME" ]]; then
        SESSION_NAME="$(date +%Y-%m)-$(whoami)"
        echo -e "${YELLOW}Usando nombre por defecto: ${SESSION_NAME}${NC}"
    fi
    
    BRANCH_NAME="training-session/${SESSION_NAME}"
    
    if git rev-parse --verify "$BRANCH_NAME" &> /dev/null; then
        echo -e "${YELLOW}⚠️  La rama ${BRANCH_NAME} ya existe${NC}"
        git checkout "$BRANCH_NAME"
    else
        git checkout -b "$BRANCH_NAME"
        echo -e "${GREEN}✅ Rama creada: ${BRANCH_NAME}${NC}"
    fi
fi

echo ""

# ========================================
# 3. Configurar Python virtual environment
# ========================================
echo -e "${BLUE}[3/8] Configurando entorno virtual Python...${NC}"

if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    echo -e "${GREEN}✅ Entorno virtual creado${NC}"
else
    echo -e "${YELLOW}⚠️  Entorno virtual ya existe${NC}"
fi

source .venv/bin/activate

# Upgrade pip
pip install --upgrade pip setuptools wheel -q

echo -e "${GREEN}✅ Entorno virtual activado${NC}"
echo ""

# ========================================
# 4. Instalar dependencias Python
# ========================================
echo -e "${BLUE}[4/8] Instalando dependencias Python...${NC}"

pip install -r requirements.txt -q
echo -e "${GREEN}✅ Dependencias instaladas${NC}"
echo ""

# ========================================
# 5. Configurar archivo .env
# ========================================
echo -e "${BLUE}[5/8] Configurando archivo .env...${NC}"

if [ -f ".env" ]; then
    echo -e "${YELLOW}⚠️  .env ya existe. No se sobreescribirá${NC}"
else
    cp .env.template .env
    echo -e "${GREEN}✅ .env creado desde template${NC}"
    echo -e "${YELLOW}⚠️  Edita .env con tus configuraciones antes de continuar${NC}"
    
    read -p "¿Quieres configurar GCP Project ID ahora? (s/n): " CONFIG_GCP
    if [[ $CONFIG_GCP == "s" || $CONFIG_GCP == "S" ]]; then
        read -p "GCP Project ID: " GCP_PROJECT
        if [[ ! -z "$GCP_PROJECT" ]]; then
            sed -i.bak "s/GCP_PROJECT_ID=your-project-id/GCP_PROJECT_ID=$GCP_PROJECT/" .env
            rm .env.bak
            echo -e "${GREEN}✅ GCP Project ID configurado${NC}"
        fi
    fi
fi

echo ""

# ========================================
# 6. Iniciar HAPI FHIR local (Docker)
# ========================================
echo -e "${BLUE}[6/8] Iniciando HAPI FHIR local...${NC}"

cd infrastructure/docker/hapi-fhir

if docker ps | grep -q hapi-fhir-hospital; then
    echo -e "${YELLOW}⚠️  HAPI FHIR ya está corriendo${NC}"
else
    docker-compose up -d
    echo -e "${GREEN}✅ HAPI FHIR iniciado${NC}"
    echo -e "${YELLOW}⏳ Esperando 30 segundos a que HAPI FHIR esté listo...${NC}"
    sleep 30
fi

cd ../../..

# Verificar HAPI FHIR
echo -n "Verificando HAPI FHIR... "
MAX_ATTEMPTS=10
ATTEMPT=0
while [ $ATTEMPT -lt $MAX_ATTEMPTS ]; do
    if curl -s http://localhost:8080/fhir/metadata > /dev/null; then
        echo -e "${GREEN}✅ HAPI FHIR respondiendo${NC}"
        break
    fi
    ATTEMPT=$((ATTEMPT + 1))
    sleep 3
done

if [ $ATTEMPT -eq $MAX_ATTEMPTS ]; then
    echo -e "${RED}❌ HAPI FHIR no responde. Verifica logs con: docker logs hapi-fhir-hospital${NC}"
fi

echo ""

# ========================================
# 7. Verificar conectividad (opcional GCP)
# ========================================
echo -e "${BLUE}[7/8] Verificando conectividad...${NC}"

# Test HAPI local
if python3 -c "import requests; r = requests.get('http://localhost:8080/fhir/metadata', timeout=5); exit(0 if r.status_code == 200 else 1)" 2>/dev/null; then
    echo -e "${GREEN}✅ HAPI FHIR local: OK${NC}"
else
    echo -e "${RED}❌ HAPI FHIR local: FAIL${NC}"
fi

# Test GCP (opcional)
read -p "¿Quieres verificar conectividad con GCP Healthcare API? (s/n): " TEST_GCP
if [[ $TEST_GCP == "s" || $TEST_GCP == "S" ]]; then
    if command -v gcloud &> /dev/null; then
        echo "Ejecuta: gcloud auth application-default login"
        echo "Luego prueba: python examples/scripts/00-test-connection.py --server gcp"
    else
        echo -e "${YELLOW}⚠️  gcloud CLI no encontrado. Instala desde: https://cloud.google.com/sdk/install${NC}"
    fi
fi

echo ""

# ========================================
# 8. Resumen y próximos pasos
# ========================================
echo -e "${BLUE}[8/8] Setup completado!${NC}"
echo ""
echo "=========================================="
echo -e "${GREEN}✅ FHIR Mastery Workshop está listo!${NC}"
echo "=========================================="
echo ""
echo "Próximos pasos:"
echo ""
echo "1. Activar entorno virtual:"
echo -e "   ${YELLOW}source .venv/bin/activate${NC}"
echo ""
echo "2. Editar configuración (si es necesario):"
echo -e "   ${YELLOW}nano .env${NC}"
echo ""
echo "3. Verificar HAPI FHIR:"
echo -e "   ${YELLOW}curl http://localhost:8080/fhir/metadata${NC}"
echo ""
echo "4. Ejecutar test de conexión:"
echo -e "   ${YELLOW}python examples/scripts/00-test-connection.py${NC}"
echo ""
echo "5. Comenzar Módulo 0:"
echo -e "   ${YELLOW}cat docs/modules/00-setup.md${NC}"
echo ""
echo "Servicios corriendo:"
echo "  • HAPI FHIR Local:  http://localhost:8080/fhir"
echo "  • HAPI FHIR UI:     http://localhost:8080"
echo ""
echo "Comandos útiles:"
echo "  • Ver logs HAPI:    docker logs -f hapi-fhir-hospital"
echo "  • Detener HAPI:     docker-compose -f infrastructure/docker/hapi-fhir/docker-compose.yml down"
echo "  • Reiniciar HAPI:   docker-compose -f infrastructure/docker/hapi-fhir/docker-compose.yml restart"
echo ""
echo -e "${GREEN}¡Buen aprendizaje! 🚀${NC}"
