#!/bin/bash
# Start Student Service Portal (Streamlit)
# Prerequisite: pip install -r requirements.txt

set -e
cd "$(dirname "$0")/.."

echo "Starting XU Student Services Portal (Streamlit)..."
echo "Open: http://localhost:8501"
echo ""

exec streamlit run app/portal.py --server.port 8501 --server.address 0.0.0.0
