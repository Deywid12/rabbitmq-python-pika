import pika
# biblioteca pika é usada para interagir com o RabbitMQ

# Função que será chamda automaticamente quando chegar uma mensagem na fila
def minha_callback(ch, method, properties, body):
    print(body)
#configura os parametros de conexão
connection_parameters = pika.ConnectionParameters(
    host='localhost',
    port=5672,
    credentials=pika.PlainCredentials(
        username='guest',
        password='guest'
    )
)

#cria a conexão com rabbitpq e abre um canal para se comunicar
channel = pika.BlockingConnection(connection_parameters).channel()

#declara de qual fila irei comsumir as mensagens
channel.queue_declare(
    queue="data_queue", #nome da fila
    durable=True #fila persistente (sobrevive mesmo se reiniciar o Rabbitmq
    )
channel.basic_consume(
    queue="data_queue", #nome da minha queue
    auto_ack=True, #confirma o recebimento da mensagem de forma automática
    on_message_callback=minha_callback #função para chamar a mensagem quando chegar
)

print(f'Listen RabbitMQ on port 5672') #mensagem para interagir no console
channel.start_consuming()   #inicia o consumo de mensagens