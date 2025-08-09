# 📦 RabbitMQ Consumer & Producer em Python

Recentemente me apronfundei nos estudos dos sistemas de mensageria, fiz esse projeto com o intuito de colocar em pratica alguns dos conhecimentos adquiridor nos estudos, esse projeto mostra como criar um **Consumer** e um **Producer** usando o **RabbitMQ** e a biblioteca [Pika](https://pika.readthedocs.io/en/stable/).

O **Producer** envia mensagens para uma fila no RabbitMQ e o **Consumer** escuta e processa essas mensagens em tempo real.

---

## 🚀 Funcionalidades
- 📤 Publicar mensagens no RabbitMQ
- 📥 Consumir mensagens de uma fila
- 🔄 Conexão persistente e fila durável
- 🐍 Código simples e fácil de entender usando Python + Pika

---

## 📋 Requisitos
- [Python 3.8+](https://www.python.org/downloads/)
- [RabbitMQ](https://www.rabbitmq.com/download.html) instalado e em execução
- Biblioteca **pika** instalada

---

## 📦 Instalação

1. **Clone o repositório**
     ```bash
     git clone https://github.com/seu-usuario/seu-repositorio.git
     cd seu-repositorio
     \
2. Instale as dependências


       pip install pika
3. Se certifique de que o RabbitMQ está rodando

        # Linux
          sudo systemctl start rabbitmq-server

        # Windows (abrir como administrador)
          rabbitmq-service start

4. Como executar
   
   4.1 Iniciar o Consumer, o consumer fica escutando a fila e processa mensagens recebidas.

       python consumer.py
   4.2 Iniciar o Producer, o Producer envia mensagens para a fila.

        python producer.py

📊 Fluxo do projeto

    flowchart LR
      A[Producer] -->|Publica mensagem| B[(RabbitMQ Queue)]
      B -->|Entrega mensagem| C[Consumer]

🛠 strutura do projeto

    .
    ├── consumer.py   # Código para consumir mensagens
    ├── producer.py   # Código para publicar mensagens
    ├── README.md     # Documentação do projeto
    └── requirements.txt # Dependências (opcional)

🤝 Contribuindo
Sinta-se à vontade para contribuir! Basta fazer um fork do repositório e enviar um Pull Request com suas melhorias.



   
   





