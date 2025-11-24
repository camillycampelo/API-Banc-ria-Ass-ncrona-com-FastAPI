# API Bancária FastAPI

## Como rodar

1. Instale os requisitos:
   ```sh
   pip install -r requirements.txt
   ```

2. Execute o servidor:
   ```sh
   uvicorn main:app --reload
   ```

3. Acesse a documentação automática:
   [http://localhost:8000/docs](http://localhost:8000/docs)

---

## Exemplos de requisições

### 1. Cadastro de usuário
```http
POST /auth/register
Content-Type: application/json

{
  "username": "joao",
  "password": "senha123"
}
```
Retorno: JWT (access_token).

---

### 2. Login do usuário
```http
POST /auth/login
Content-Type: application/x-www-form-urlencoded

username=joao&password=senha123
```
Retorno: JWT (access_token).

---

### 3. Realizar depósito/saque
```http
POST /transaction
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "type": "deposit",
  "amount": 100.0
}
```
```http
POST /transaction
Authorization: Bearer <access_token>
Content-Type: application/json

{
  "type": "withdraw",
  "amount": 50.0
}
```

---

### 4. Consultar extrato
```http
GET /statement
Authorization: Bearer <access_token>
```
Retorno:
```json
{
  "balance": 50.0,
  "transactions": [
    {
      "id": 1,
      "type": "deposit",
      "amount": 100.0,
      "timestamp": "2025-11-24T..."
    },
    {
      "id": 2,
      "type": "withdraw",
      "amount": 50.0,
      "timestamp": "2025-11-24T..."
    }
  ]
}
```