from flask import Blueprint, render_template, redirect, url_for, flash, request, session
from src.clients.api_client import APIClient, APIError

cliente_bp = Blueprint('clientes', __name__)


def _client():
    return APIClient(session.get('api_token'))

@cliente_bp.route('/')
def index():
    q = request.args.get('q', '').strip()
    try:
        data = _client().get('/clientes/')
        print(f"data: {data}")  # Debugging line to check the structure of the response
        clientes = APIClient.as_list(data)
    except APIError as e:        
        clientes = []

    print(clientes)  # Debugging line to check the structure of the response
    return render_template('ListaClientes.html', clientes=clientes, q=q)