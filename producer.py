from time import sleep
from json import dumps
from kafka import KafkaProducer

topic_name = 'hello_world'

# Create a Kafka producer instance
producer = KafkaProducer(
    bootstrap_servers=['localhost:9092'],
    value_serializer=lambda x: dumps(x).encode('utf-8'),
    acks='all'  
)

for e in range(10000):
    data = {'number': e}
    print("Sending:", data)
    producer.send(topic_name, value=data)
   # sleep(5)  # wait 5 seconds between sends

producer.flush()
producer.close()