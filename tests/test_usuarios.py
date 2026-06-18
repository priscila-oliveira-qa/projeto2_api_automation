import requests
import pytest
from utils.data_generator import generate_user_data

BASE_URL = "https://serverest.dev"

def test_create_user_success():
    """Cenário Positivo: Criação de usuário com sucesso (201)."""
    user_payload = generate_user_data()
    
    response = requests.post(f"{BASE_URL}/usuarios", json=user_payload)
    
    assert response.status_code == 201
    assert response.json()["message"] == "Cadastro realizado com sucesso"
    assert "_id" in response.json()

def test_create_user_duplicate_email():
    """Cenário Negativo: Valida bloqueio de e-mail duplicado (400)."""
    # 1. Cria o primeiro usuário
    user_payload = generate_user_data()
    first_response = requests.post(f"{BASE_URL}/usuarios", json=user_payload)
    assert first_response.status_code == 201
    
    # 2. Gera novos dados, mas copia o e-mail do primeiro
    duplicate_payload = generate_user_data()
    duplicate_payload["email"] = user_payload["email"]
    
    second_response = requests.post(f"{BASE_URL}/usuarios", json=duplicate_payload)
    
    # 3. Valida se a API barrou o e-mail repetido
    assert second_response.status_code == 400
    assert second_response.json()["message"] == "Este email já está sendo usado"