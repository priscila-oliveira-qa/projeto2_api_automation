from faker import Faker

# Inicializa o Faker em português do Brasil
fake = Faker('pt_BR')

def generate_user_data():
    """Gera massa de dados no formato exato que a ServeRest exige."""
    return {
        "nome": fake.name(),
        "email": fake.email(),
        "password": fake.password(length=10),
        "administrador": "true"  # A ServeRest aceita como string "true" minúscula
    }