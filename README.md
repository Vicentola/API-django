# Desafio Back-end: API de Integração Aladdin

API REST desenvolvida em Django que consulta dados de preços de tapetes de um serviço externo e os expõe de forma documentada.

---

## Tecnologias utilizadas

- Python 3.13
- Django 6.0
- Django REST Framework
- drf-spectacular (Swagger/OpenAPI)
- requests

---

## Como rodar o projeto

### 1. Clone o repositório

```bash
git clone <https://github.com/Vicentola/API-django>
cd desafio_aladdin
```

### 2. Crie e ative o ambiente virtual

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install django djangorestframework django-cors-headers requests drf-spectacular
```

### 4. Rode as migrações

```bash
python manage.py migrate
```

### 5. Inicie o servidor

```bash
python manage.py runserver
```

---

## Endpoints

### GET `/api/precos/`

Consulta a API externa de preços e retorna os dados junto com a data informada.

**Parâmetro:**

| Parâmetro | Tipo   | Obrigatório | Descrição                  |
|-----------|--------|-------------|----------------------------|
| data      | string | Sim         | Data no formato YYYY-MM-DD |

**Exemplo de requisição:**
```
GET http://127.0.0.1:8000/api/precos/?data=2026-05-31
```

**Exemplo de resposta (200 OK):**
```json
{
    "data": "2026-05-31",
    "precos": [
        {
            "id": 1,
            "nome": "Triângulo",
            "tipo": 2,
            "valor_m2": 6.61
        },
        {
            "id": 2,
            "nome": "Círculo",
            "tipo": 3,
            "valor_m2": 2.46
        }
    ]
}
```

**Resposta sem parâmetro (400 Bad Request):**
```json
{
    "erro": "o parametro data e obrigatorio! ex: ?data=2026-05-31"
}
```

**Resposta com API externa fora do ar (503 Service Unavailable):**
```json
{
    "erro": "erro ao acessar a API externa. tente novamente depois."
}
```

---

## Documentação interativa (Swagger)

Com o servidor rodando, acesse:

```
http://127.0.0.1:8000/docs/
```

---

## Estrutura do projeto

```
desafio_aladdin/
├── core/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── precos/
│   ├── views.py
│   ├── urls.py
│   └── ...
├── manage.py
└── README.md
```

---

## Dificuldades encontradas

- **Início do projeto:** Dificuldade em saber por onde começar, quais pacotes instalar e como resolver os erros iniciais de configuração.
- **URL patterns:** Não sabia que eram necessários dois arquivos de URLs — um no `core` (projeto) e outro no app `precos`. Isso causou vários erros até entender a separação de responsabilidades.
- **Banco de dados:** Esqueci de rodar as migrações (`python manage.py migrate`), o que causava erros ao acessar os endpoints.
- **Conceitos de API:** No início tinha dúvidas sobre os conceitos de GET, POST, PUT, DELETE, request/response. Fiz um resumo escrito para fixar melhor a teoria antes de partir para a prática.

O que mais ajudou foi **criar um projeto separado primeiro** para estudar e entender a estrutura do Django REST Framework, e só depois aplicar o conhecimento no desafio.

---

## Referências

- [Como criar uma API em Django - Criando um CRUD - Aula Completa](https://www.youtube.com/watch?v=Q2tEqNfgIXM)
- [Documentação oficial do Django](https://docs.djangoproject.com/)
- [Documentação do Django REST Framework](https://www.django-rest-framework.org/)
- [drf-spectacular](https://drf-spectacular.readthedocs.io/)
- [Stack Overflow](https://stackoverflow.com/)
- [W3Schools](https://www.w3schools.com/)
- [GeeksforGeeks](https://www.geeksforgeeks.org/)
