from fastapi import FastAPI

app = FastAPI(
    title="SecureGuard API",
    description="Sistema de autenticação e segurança desenvolvido em Python.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "mensagem": "Bem-vindo ao SecureGuard!"
    }


@app.get("/health")
def health():
    return {
        "status": "online"
    }