import pika

conections_parameters = pika.ConnectionParameters(
    host='localhost',
    port=5672,
    credentials=pika.PlainCredentials(
        username='guest',
        password='guest'
    )
)

channel = pika.BlockingConnection(conections_parameters).channel()

channel.basic_publish(
    exchange="data_exchange",
    routing_key="",
    body="estouMandandoumaMensagem",
    properties=pika.BasicProperties(
        delivery_mode=2
    )
)